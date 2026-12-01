"""libcst-based rewriting of legacy Qiskit code.

Three passes:
  1. ContextCollector  - learns how qiskit is imported (aliases, names, star imports).
  2. Migrator          - rewrites imports, removed functions and removed circuit methods.
  3. ResidualScanner   - reports legacy usages that could not be migrated automatically.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import libcst as cst
from libcst.helpers import get_full_name_for_node
from libcst.metadata import ParentNodeProvider, PositionProvider

from . import rules
from .rules import Drop, Flag, Keep, Move

STAR_LEGACY_NAMES = {"execute", "Aer", "BasicAer", "assemble", "IBMQ"}
EXECUTE_TARGETS = {("qiskit", "execute"), ("qiskit.execute_function", "execute")}
ASSEMBLE_TARGETS = {("qiskit", "assemble"), ("qiskit.compiler", "assemble")}


@dataclass
class Finding:
    kind: str  # "change" | "manual" | "info"
    rule: str
    message: str
    line: int | None = None
    cell: int | None = None

    def location(self) -> str:
        loc = []
        if self.cell is not None:
            loc.append(f"cell {self.cell}")
        if self.line is not None:
            loc.append(f"line {self.line}")
        return ", ".join(loc) or "-"


def dotted(node: cst.CSTNode) -> str | None:
    if isinstance(node, cst.Name):
        return node.value
    if isinstance(node, cst.Attribute):
        base = dotted(node.value)
        return f"{base}.{node.attr.value}" if base else None
    return None


def _clean_args(args) -> list[cst.Arg]:
    """Reset commas so libcst regenerates them consistently after reordering."""
    return [a.with_changes(comma=cst.MaybeSentinel.DEFAULT) for a in args]


def _is_qiskit_module(module: str) -> bool:
    return module == "qiskit" or module.startswith("qiskit.")


# ======================================================================================
# Pass 1: context
# ======================================================================================


@dataclass
class Context:
    qiskit_aliases: set[str] = field(default_factory=set)
    imported: dict[str, tuple[str, str]] = field(default_factory=dict)  # local -> (module, name)
    star_modules: set[str] = field(default_factory=set)
    bound: set[str] = field(default_factory=set)  # every name bound by an import
    plain_modules: set[str] = field(default_factory=set)  # `import X` (no alias)
    uses_qiskit: bool = False
    assemble_candidates: dict[str, cst.Call] = field(default_factory=dict)
    star_names_used: set[str] = field(default_factory=set)
    circuit_vars: set[str] = field(default_factory=set)
    non_circuit_vars: set[str] = field(default_factory=set)
    non_qiskit_modules: set[str] = field(default_factory=set)
    local_non_circuit_classes: set[str] = field(default_factory=set)

    def resolve(self, local: str) -> tuple[str, str] | None:
        if local in self.imported:
            return self.imported[local]
        if "qiskit" in self.star_modules and local in STAR_LEGACY_NAMES:
            return ("qiskit", local)
        return None

    def normalize(self, name: str | None) -> str | None:
        if not name:
            return None
        root, _, rest = name.partition(".")
        if root in self.qiskit_aliases:
            return "qiskit" + ("." + rest if rest else "")
        return None

    def transpile_local(self) -> str | None:
        for local, target in self.imported.items():
            if target in {("qiskit", "transpile"), ("qiskit.compiler", "transpile")}:
                return local
        return None

    def is_circuit_ref(self, node: cst.BaseExpression) -> bool:
        """True if `node` refers to qiskit's QuantumCircuit class."""
        name = dotted(node)
        if not name:
            return False
        if "." not in name:
            target = self.resolve(name)
            if target in {
                ("qiskit", "QuantumCircuit"),
                ("qiskit.circuit", "QuantumCircuit"),
                ("qiskit.circuit.quantumcircuit", "QuantumCircuit"),
            }:
                return True
            return "qiskit" in self.star_modules and name == "QuantumCircuit"
        norm = self.normalize(name)
        return norm in {
            "qiskit.QuantumCircuit",
            "qiskit.circuit.QuantumCircuit",
            "qiskit.circuit.quantumcircuit.QuantumCircuit",
        }

    def is_circuit_type(self, ann: cst.BaseExpression) -> bool:
        """True if a type annotation refers to QuantumCircuit (including Optional / Union)."""
        if isinstance(ann, cst.SimpleString):
            inner = ann.evaluated_value.strip()
            return inner == "QuantumCircuit" or inner.endswith(".QuantumCircuit")
        if self.is_circuit_ref(ann):
            return True
        if isinstance(ann, cst.BinaryOperation) and isinstance(ann.operator, cst.BitOr):
            return self.is_circuit_type(ann.left) or self.is_circuit_type(ann.right)
        if isinstance(ann, cst.Subscript):
            sub_name = dotted(ann.value) or ""
            if sub_name.split(".")[-1] in {"Optional", "Union"}:
                return any(
                    isinstance(el.slice, cst.Index) and self.is_circuit_type(el.slice.value)
                    for el in ann.slice
                )
        return False

    def is_circuit_expr(self, node: cst.BaseExpression) -> bool:
        """True if `node` is statically known to evaluate to a QuantumCircuit."""
        if isinstance(node, cst.Call):
            if self.is_circuit_ref(node.func):
                return True
            if isinstance(node.func, cst.Attribute):
                if self.is_circuit_ref(node.func.value) and node.func.attr.value in rules.CIRCUIT_CLASSMETHODS:
                    return True
                if node.func.attr.value in rules.CIRCUIT_RETURNING_METHODS and self.is_circuit_expr(node.func.value):
                    return True
            fname = dotted(node.func)
            if fname and (
                self.resolve(fname) in {("qiskit", "transpile"), ("qiskit.compiler", "transpile")}
                or self.normalize(fname) in {"qiskit.transpile", "qiskit.compiler.transpile"}
            ):
                if node.args and node.args[0].keyword is None and not node.args[0].star:
                    return self.is_circuit_expr(node.args[0].value)
            return False
        name = dotted(node)
        return bool(name and name in self.circuit_vars)

    def is_known_non_circuit_expr(self, node: cst.BaseExpression) -> bool:
        """True if `node` is statically known to be a non-circuit object."""
        if isinstance(
            node,
            (
                cst.SimpleString,
                cst.FormattedString,
                cst.ConcatenatedString,
                cst.List,
                cst.Dict,
                cst.Tuple,
                cst.Set,
                cst.Integer,
                cst.Float,
            ),
        ):
            return True
        if isinstance(node, cst.Call):
            cname = dotted(node.func)
            if not cname:
                return False
            root = cname.split(".")[0]
            if "." not in cname and cname in self.local_non_circuit_classes:
                return True
            return root in self.non_qiskit_modules or root in self.qiskit_aliases
        name = dotted(node)
        if not name:
            return False
        root = name.split(".")[0]
        return (
            root in self.qiskit_aliases
            or root in self.non_qiskit_modules
            or name in self.non_circuit_vars
        )


class ContextCollector(cst.CSTVisitor):
    def __init__(self, ctx: Context) -> None:
        self.ctx = ctx

    def visit_Import(self, node: cst.Import) -> None:
        for alias in node.names:
            name = get_full_name_for_node(alias.name) or ""
            is_qiskit = name.startswith("qiskit")
            if is_qiskit:
                self.ctx.uses_qiskit = True
            if alias.asname is not None:
                local = alias.asname.name.value
                self.ctx.bound.add(local)
                if name == "qiskit":
                    self.ctx.qiskit_aliases.add(local)
                elif not is_qiskit:
                    self.ctx.non_qiskit_modules.add(local)
            else:
                root = name.split(".")[0]
                self.ctx.bound.add(root)
                self.ctx.plain_modules.add(name)
                if root == "qiskit":
                    self.ctx.qiskit_aliases.add("qiskit")
                elif not is_qiskit:
                    self.ctx.non_qiskit_modules.add(root)

    def visit_ImportFrom(self, node: cst.ImportFrom) -> None:
        if node.relative or node.module is None:
            return
        module = get_full_name_for_node(node.module) or ""
        is_qiskit = module.startswith("qiskit")
        if is_qiskit:
            self.ctx.uses_qiskit = True
        if isinstance(node.names, cst.ImportStar):
            self.ctx.star_modules.add(module)
            return
        for alias in node.names:
            name = get_full_name_for_node(alias.name) or ""
            local = alias.asname.name.value if alias.asname else name
            self.ctx.imported[local] = (module, name)
            self.ctx.bound.add(local)
            if not is_qiskit:
                self.ctx.non_qiskit_modules.add(local)

    def visit_ClassDef(self, node: cst.ClassDef) -> None:
        if not any(self.ctx.is_circuit_ref(arg.value) for arg in node.bases):
            self.ctx.local_non_circuit_classes.add(node.name.value)

    def visit_Assign(self, node: cst.Assign) -> None:
        if len(node.targets) == 1:
            target = node.targets[0].target
            if isinstance(target, cst.Name) and isinstance(node.value, cst.Call):
                fname = dotted(node.value.func) or ""
                if fname.split(".")[-1] == "assemble":
                    self.ctx.assemble_candidates[target.value] = node.value
            target_name = dotted(target)
            if target_name is not None:
                if self.ctx.is_circuit_expr(node.value):
                    self.ctx.circuit_vars.add(target_name)
                    self.ctx.non_circuit_vars.discard(target_name)
                elif self.ctx.is_known_non_circuit_expr(node.value) and target_name not in self.ctx.circuit_vars:
                    self.ctx.non_circuit_vars.add(target_name)

    def visit_AnnAssign(self, node: cst.AnnAssign) -> None:
        target_name = dotted(node.target)
        if target_name is None:
            return
        if self.ctx.is_circuit_type(node.annotation.annotation) or (
            node.value is not None and self.ctx.is_circuit_expr(node.value)
        ):
            self.ctx.circuit_vars.add(target_name)
            self.ctx.non_circuit_vars.discard(target_name)
        elif (
            node.value is not None
            and self.ctx.is_known_non_circuit_expr(node.value)
            and target_name not in self.ctx.circuit_vars
        ):
            self.ctx.non_circuit_vars.add(target_name)

    def visit_Param(self, node: cst.Param) -> None:
        if node.annotation is not None and self.ctx.is_circuit_type(node.annotation.annotation):
            self.ctx.circuit_vars.add(node.name.value)

    def visit_Name(self, node: cst.Name) -> None:
        if node.value in STAR_LEGACY_NAMES:
            self.ctx.star_names_used.add(node.value)


# ======================================================================================
# Pass 2: migration
# ======================================================================================


class Migrator(cst.CSTTransformer):
    METADATA_DEPENDENCIES = (PositionProvider, ParentNodeProvider)

    def __init__(self, ctx: Context, findings: list[Finding], requires: set[str],
                 cell: int | None = None) -> None:
        super().__init__()
        self.ctx = ctx
        self.findings = findings
        self.requires = requires
        self.cell = cell
        self.needed: list[tuple[str, str | None]] = []  # (module, name) / (module, None)
        self.dropped_manual: dict[str, str] = {}  # local name -> note
        self._import_depth = 0

    # ---------------------------------------------------------------- helpers
    def _line(self, node: cst.CSTNode) -> int | None:
        try:
            return self.get_metadata(PositionProvider, node).start.line
        except KeyError:
            return None

    def _add(self, kind: str, rule: str, node: cst.CSTNode | None, message: str) -> None:
        line = self._line(node) if node is not None else None
        self.findings.append(Finding(kind, rule, message, line, self.cell))

    def _need(self, module: str, name: str | None = None) -> None:
        if (module, name) not in self.needed:
            self.needed.append((module, name))

    def _parent(self, node: cst.CSTNode) -> cst.CSTNode | None:
        try:
            return self.get_metadata(ParentNodeProvider, node)
        except KeyError:
            return None

    # ---------------------------------------------------------------- imports
    def visit_Import(self, node: cst.Import) -> None:
        self._import_depth += 1

    def leave_Import(self, original, updated):
        self._import_depth -= 1
        return updated

    def visit_ImportFrom(self, node: cst.ImportFrom) -> None:
        self._import_depth += 1

    def leave_ImportFrom(self, original, updated):
        self._import_depth -= 1
        return updated

    def leave_SimpleStatementLine(self, original: cst.SimpleStatementLine,
                                  updated: cst.SimpleStatementLine):
        if len(updated.body) == 1:
            stmt = updated.body[0]
            new: list[str] | None = None
            if isinstance(stmt, cst.ImportFrom):
                new = self._rewrite_import_from(stmt, original.body[0])
            elif isinstance(stmt, cst.Import):
                new = self._rewrite_import(stmt, original.body[0])
            if new is not None:
                if not new:
                    return cst.RemoveFromParent()
                lines = [cst.parse_statement(src + "\n") for src in new]
                lines[0] = lines[0].with_changes(leading_lines=updated.leading_lines)
                return cst.FlattenSentinel(lines)
            with_stmt = self._rewrite_c_if(updated, original)
            if with_stmt is not None:
                return with_stmt
        return updated

    def _rewrite_import_from(self, node: cst.ImportFrom, orig: cst.CSTNode) -> list[str] | None:
        if node.relative or node.module is None:
            return None
        module = get_full_name_for_node(node.module) or ""
        if not _is_qiskit_module(module):
            return None

        if isinstance(node.names, cst.ImportStar):
            return self._rewrite_star(module, node, orig)

        groups: dict[str, list[str]] = {}
        changed = False
        transpile_bound = self.ctx.transpile_local() is not None
        for alias in node.names:
            name = get_full_name_for_node(alias.name) or ""
            local = alias.asname.name.value if alias.asname else name
            fmt = name if name == local else f"{name} as {local}"

            if (module, name) in EXECUTE_TARGETS:
                changed = True
                if not transpile_bound:
                    groups.setdefault("qiskit", []).append("transpile")
                self._add("change", "execute-import", orig,
                          "execute() was removed in Qiskit 1.0; importing transpile instead "
                          "(calls rewritten to backend.run(transpile(...))).")
                continue

            action = rules.resolve_from_import(module, name)
            if isinstance(action, Keep):
                groups.setdefault(module, []).append(fmt)
            elif isinstance(action, Move):
                changed = True
                new_name = action.name
                groups.setdefault(action.module, []).append(
                    new_name if new_name == local else f"{new_name} as {local}")
                self._add("change", "import-move", orig,
                          f"from {module} import {name} -> from {action.module} import "
                          f"{new_name}. {action.note}".strip())
                if action.requires:
                    self.requires.add(action.requires)
            elif isinstance(action, Drop):
                changed = True
                if action.manual:
                    self.dropped_manual[local] = action.note
                self._add("manual" if action.manual else "change", "import-drop", orig,
                          f"Removed import of {module}.{name}: {action.note}")
            elif isinstance(action, Flag):
                groups.setdefault(module, []).append(fmt)
                self._add("manual", "removed-api", orig, f"{module}.{name}: {action.note}")

        if not changed:
            return None
        out = []
        for mod, names in groups.items():
            unique = list(dict.fromkeys(names))
            if unique:
                out.append(f"from {mod} import {', '.join(unique)}")
        return out

    def _rewrite_star(self, module: str, node: cst.ImportFrom, orig) -> list[str] | None:
        if module == "qiskit":
            extra = []
            if "Aer" in self.ctx.star_names_used:
                extra.append("from qiskit_aer import Aer")
            if "BasicAer" in self.ctx.star_names_used:
                extra.append("from qiskit_aer import Aer as BasicAer")
            if extra:
                self.requires.add("qiskit-aer")
                self._add("change", "star-import", orig,
                          "`from qiskit import *` no longer provides Aer/BasicAer; added explicit "
                          "imports from qiskit_aer.")
                return ["from qiskit import *", *extra]
            return None
        action = rules.resolve_module(module)
        if isinstance(action, Drop):
            self._add("change", "import-drop", orig, f"Removed `from {module} import *`: "
                                                     f"{action.note}")
            return []
        if isinstance(action, Move):
            if action.requires:
                self.requires.add(action.requires)
            self._add("change", "import-move", orig, f"{module} -> {action.module}")
            return [f"from {action.module} import *"]
        if isinstance(action, Flag):
            self._add("manual", "removed-api", orig, f"{module}: {action.note}")
        return None

    def _rewrite_import(self, node: cst.Import, orig) -> list[str] | None:
        out: list[str] = []
        changed = False
        for alias in node.names:
            name = get_full_name_for_node(alias.name) or ""
            asname = alias.asname.name.value if alias.asname else None
            action = rules.resolve_module(name) if _is_qiskit_module(name) else Keep()
            if isinstance(action, Move):
                changed = True
                out.append(f"import {action.module}" + (f" as {asname}" if asname else ""))
                if asname is None and "qiskit" not in self.ctx.plain_modules:
                    out.append("import qiskit")  # keep `qiskit` bound for other references
                if action.requires:
                    self.requires.add(action.requires)
                self._add("change", "import-move", orig, f"import {name} -> import "
                                                         f"{action.module}. {action.note}")
            elif isinstance(action, Drop):
                changed = True
                self._add("change", "import-drop", orig, f"Removed `import {name}`: {action.note}")
            else:
                if isinstance(action, Flag):
                    self._add("manual", "removed-api", orig, f"{name}: {action.note}")
                out.append(f"import {name}" + (f" as {asname}" if asname else ""))
        if not changed:
            return None
        return list(dict.fromkeys(out))

    # ---------------------------------------------------------------- attributes
    def leave_Attribute(self, original: cst.Attribute, updated: cst.Attribute):
        if self._import_depth:
            return updated
        name = dotted(original)
        norm = self.ctx.normalize(name)
        if norm is None or norm not in rules.ATTRIBUTE_REWRITES:
            return updated
        target, needed_module = rules.ATTRIBUTE_REWRITES[norm]
        root = name.split(".")[0]
        if target.startswith("qiskit.") and root != "qiskit":
            target = root + target[len("qiskit"):]
        if needed_module:
            self._need(needed_module)
            self.requires.add(needed_module.replace("_", "-"))
        self._add("change", "attribute-move", original, f"{name} -> {target}")
        return cst.parse_expression(target)

    # ---------------------------------------------------------------- calls
    def _is_execute(self, func: cst.BaseExpression) -> bool:
        if isinstance(func, cst.Name):
            return self.ctx.resolve(func.value) in EXECUTE_TARGETS
        return self.ctx.normalize(dotted(func)) in {"qiskit.execute",
                                                     "qiskit.execute_function.execute"}

    def _is_assemble(self, func: cst.BaseExpression) -> bool:
        if isinstance(func, cst.Name):
            return self.ctx.resolve(func.value) in ASSEMBLE_TARGETS
        return self.ctx.normalize(dotted(func)) in {"qiskit.assemble",
                                                     "qiskit.compiler.assemble"}

    def leave_Call(self, original: cst.Call, updated: cst.Call):
        func = updated.func
        if self._is_execute(original.func):
            return self._rewrite_execute(original, updated)
        if self._is_assemble(original.func):
            return self._unwrap_assemble(original, updated)
        if isinstance(func, cst.Name) and \
                self.ctx.resolve(func.value) == ("qiskit.tools.monitor", "job_monitor"):
            if updated.args and updated.args[0].keyword is None:
                self._add("change", "job-monitor", original,
                          "job_monitor(job) -> job.result() (blocks until the job finishes).")
                return cst.Call(func=cst.Attribute(value=updated.args[0].value,
                                                   attr=cst.Name("result")))
        if isinstance(func, cst.Attribute):
            if func.attr.value == "get_backend" and updated.args:
                first = updated.args[0]
                if isinstance(first.value, cst.SimpleString):
                    raw = first.value.value.strip("'\"")
                    if raw == "qasm_simulator":
                        q = first.value.value[0]
                        new_arg = first.with_changes(value=cst.SimpleString(f"{q}aer_simulator{q}"))
                        self._add("change", "aer-backend", original,
                                  "get_backend('qasm_simulator') -> get_backend('aer_simulator') (enables modern dynamic circuits and if_else support).")
                        updated = updated.with_changes(args=[new_arg, *updated.args[1:]])
            if func.attr.value == "run" and original.args:
                updated = self._attach_assemble_options(original, updated)
            if self.ctx.uses_qiskit:
                return self._rewrite_method(original, updated)
        return updated

    def _rewrite_execute(self, original: cst.Call, updated: cst.Call):
        args = list(updated.args)
        if any(a.star for a in args):
            self._add("manual", "execute", original, "execute(*args/**kwargs) could not be "
                                                     "migrated automatically.")
            return updated
        pos = [a for a in args if a.keyword is None]
        kw = {a.keyword.value: a for a in args if a.keyword is not None}
        circ = pos[0].value if pos else (kw.pop("experiments").value if "experiments" in kw
                                         else None)
        backend = pos[1].value if len(pos) > 1 else (kw.pop("backend").value if "backend" in kw
                                                     else None)
        if circ is None or backend is None or len(pos) > 2:
            self._add("manual", "execute", original, "execute() call has an unexpected signature;"
                                                     " migrate to transpile() + backend.run().")
            return updated

        t_kws, r_kws, pass_manager = [], [], None
        for key, arg in kw.items():
            if key in rules.TRANSPILE_KWARGS:
                t_kws.append(arg)
            elif key in rules.REMOVED_TRANSPILE_KWARGS:
                self._add("manual", "execute", original,
                          f"Dropped `{key}=`: {rules.REMOVED_TRANSPILE_KWARGS[key]}")
            elif key == "pass_manager":
                pass_manager = arg.value
            else:
                r_kws.append(arg)

        if isinstance(updated.func, cst.Name):
            transpile_func: cst.BaseExpression = cst.Name(self.ctx.transpile_local() or "transpile")
        else:
            root = dotted(updated.func).split(".")[0]
            transpile_func = cst.parse_expression(f"{root}.transpile")

        if pass_manager is not None:
            compiled = cst.Call(func=cst.Attribute(value=pass_manager, attr=cst.Name("run")),
                                args=[cst.Arg(circ)])
        else:
            compiled = cst.Call(func=transpile_func,
                                args=_clean_args([cst.Arg(circ), cst.Arg(backend.deep_clone()),
                                                  *t_kws]))
        if isinstance(backend, cst.Call):
            self._add("info", "execute", original, "The backend expression is evaluated twice "
                                                   "after migration; consider storing it in a "
                                                   "variable.")
        self._add("change", "execute", original,
                  "execute(circ, backend, ...) -> backend.run(transpile(circ, backend), ...)")
        return cst.Call(func=cst.Attribute(value=backend, attr=cst.Name("run")),
                        args=_clean_args([cst.Arg(compiled), *r_kws]))

    def _run_kwargs_of_assemble(self, call: cst.Call) -> list[cst.Arg]:
        return [a for a in call.args
                if a.keyword is not None and a.keyword.value in rules.ASSEMBLE_RUN_KWARGS]

    def _unwrap_assemble(self, original: cst.Call, updated: cst.Call):
        pos = [a for a in updated.args if a.keyword is None and not a.star]
        if len(pos) != 1 or any(a.star for a in updated.args):
            self._add("manual", "assemble", original, "assemble() call could not be unwrapped "
                                                      "automatically.")
            return updated
        ignored = [a.keyword.value for a in updated.args
                   if a.keyword is not None and a.keyword.value not in rules.ASSEMBLE_RUN_KWARGS]
        if ignored:
            self._add("info", "assemble", original,
                      f"Ignored assemble() options with no backend.run() equivalent: {ignored}")
        run_kws = self._run_kwargs_of_assemble(updated)
        if run_kws and not self._assemble_options_reattached(original):
            names = [a.keyword.value for a in run_kws]
            self._add("manual", "assemble", original,
                      f"assemble() options {names} could not be moved automatically; pass them "
                      "to backend.run().")
        self._add("change", "assemble", original,
                  "assemble(circ) -> circ (backend.run() accepts circuits directly).")
        return pos[0].value

    def _assemble_options_reattached(self, call: cst.Call) -> bool:
        parent = self._parent(call)
        if isinstance(parent, cst.Arg):
            grand = self._parent(parent)
            return isinstance(grand, cst.Call) and isinstance(grand.func, cst.Attribute) \
                and grand.func.attr.value == "run"
        if isinstance(parent, cst.Assign) and len(parent.targets) == 1 \
                and isinstance(parent.targets[0].target, cst.Name):
            return parent.targets[0].target.value in self.ctx.assemble_candidates
        return False

    def _attach_assemble_options(self, original: cst.Call, updated: cst.Call) -> cst.Call:
        first = original.args[0]
        if first.keyword is not None:
            return updated
        extra: list[cst.Arg] = []
        if isinstance(first.value, cst.Call) and self._is_assemble(first.value.func):
            extra = self._run_kwargs_of_assemble(first.value)
        elif isinstance(first.value, cst.Name):
            cand = self.ctx.assemble_candidates.get(first.value.value)
            if cand is not None and self._is_assemble(cand.func):
                extra = self._run_kwargs_of_assemble(cand)
        if not extra:
            return updated
        existing = {a.keyword.value for a in updated.args if a.keyword is not None}
        extra = [a.deep_clone() for a in extra if a.keyword.value not in existing]
        if not extra:
            return updated
        self._add("change", "assemble", original,
                  f"Moved assemble() options {[a.keyword.value for a in extra]} to backend.run().")
        return updated.with_changes(args=_clean_args([*updated.args, *extra]))

    # ---------------------------------------------------------------- circuit methods
    def _classify_receiver(self, receiver: cst.BaseExpression) -> str:
        """Return 'circuit' | 'non_circuit' | 'unknown' for a method call receiver."""
        if self.ctx.is_circuit_expr(receiver):
            return "circuit"
        if self.ctx.is_known_non_circuit_expr(receiver):
            return "non_circuit"
        return "unknown"

    def _rewrite_method(self, original: cst.Call, updated: cst.Call):
        func: cst.Attribute = updated.func
        method = func.attr.value
        recv_kind = self._classify_receiver(func.value)
        if recv_kind == "non_circuit":
            return updated
        args = list(updated.args)
        pos = [a for a in args if a.keyword is None and not a.star]
        has_star = any(a.star for a in args)

        def flag_ambiguous() -> cst.Call:
            self._add(
                "manual",
                "circuit-method",
                original,
                f"Ambiguous receiver for .{method}(): could not confirm it is a QuantumCircuit; "
                "left unchanged for manual review.",
            )
            return updated

        def renamed(new: str, new_args=None) -> cst.Call:
            self._add("change", "circuit-method", original, f".{method}() -> .{new}()")
            call = updated.with_changes(func=func.with_changes(attr=cst.Name(new)))
            if new_args is not None:
                call = call.with_changes(args=_clean_args(new_args))
            return call

        # Ambiguous method names (e.g. .diagonal(), .hamiltonian(), .i(), .squ()) are only
        # auto-rewritten when the receiver is known to be a QuantumCircuit.
        if method in rules.AMBIGUOUS_AUTO_METHODS:
            if method == "i" and len(pos) >= 1:
                return renamed("id") if recv_kind == "circuit" else flag_ambiguous()
            if method == "squ" and len(pos) == len(args) == 2:
                return renamed("unitary") if recv_kind == "circuit" else flag_ambiguous()
            if method == "diagonal" and len(pos) == len(args) == 2:
                if recv_kind != "circuit":
                    return flag_ambiguous()
                self._need("qiskit.circuit.library", "DiagonalGate")
                gate = cst.Call(func=cst.Name("DiagonalGate"), args=[cst.Arg(pos[0].value)])
                return renamed("append", [cst.Arg(gate), cst.Arg(pos[1].value)])
            if method == "hamiltonian" and len(pos) == 3 and not has_star:
                if recv_kind != "circuit":
                    return flag_ambiguous()
                self._need("qiskit.circuit.library", "HamiltonianGate")
                label = [a for a in args if a.keyword is not None and a.keyword.value == "label"]
                gate = cst.Call(
                    func=cst.Name("HamiltonianGate"),
                    args=_clean_args([cst.Arg(pos[0].value), cst.Arg(pos[1].value), *label]),
                )
                return renamed("append", [cst.Arg(gate), cst.Arg(pos[2].value)])
            return updated

        is_qiskit_specific = (
            method in rules.METHOD_RENAMES
            or (method == "u2" and not has_star and len(pos) in {0, 3})
            or (method == "cu3" and not has_star)
            or (method == "qasm" and isinstance(func.value, (cst.Name, cst.Attribute, cst.Subscript)))
        )
        if is_qiskit_specific and isinstance(func.value, cst.Call) and recv_kind != "circuit":
            return flag_ambiguous()

        if method in rules.METHOD_RENAMES:
            return renamed(rules.METHOD_RENAMES[method])
        if method == "u2" and not has_star:
            self._need("math")
            half_pi = cst.parse_expression("math.pi / 2")
            if len(pos) == 3:
                return renamed("u", [cst.Arg(half_pi), *args])
            if len(pos) == 0:
                return renamed("u", [cst.Arg(half_pi, keyword=cst.Name("theta")), *args])
        if method == "cu3" and not has_star:
            if len(pos) >= 3:
                new_args = list(args)
                idx = args.index(pos[2]) + 1
                new_args.insert(idx, cst.Arg(cst.Integer("0")))
                return renamed("cu", new_args)
            return renamed("cu", [*args, cst.Arg(cst.Integer("0"), keyword=cst.Name("gamma"))])
        if method == "qasm" and isinstance(func.value, (cst.Name, cst.Attribute, cst.Subscript)):
            kws = {a.keyword.value for a in args if a.keyword is not None}
            if pos or "filename" in kws or has_star:
                self._add("manual", "circuit-method", original,
                          "QuantumCircuit.qasm(...) with arguments: use qiskit.qasm2.dump/dumps.")
                return updated
            if kws - {"formatted", "encoding"}:
                return updated
            self._need("qiskit", "qasm2")
            self._add("change", "circuit-method", original, ".qasm() -> qasm2.dumps(circuit)")
            return cst.Call(func=cst.parse_expression("qasm2.dumps"), args=[cst.Arg(func.value)])
        if method in rules.METHOD_MANUAL:
            self._add("manual", "circuit-method", original, rules.METHOD_MANUAL[method])
        return updated

    def _rewrite_c_if(self, updated: cst.SimpleStatementLine, original: cst.SimpleStatementLine):
        """`qc.gate(...).c_if(reg, val)` -> `with qc.if_test((reg, val)): qc.gate(...)`."""
        stmt = updated.body[0]
        if not isinstance(stmt, cst.Expr) or not isinstance(stmt.value, cst.Call):
            return None
        call = stmt.value
        if not (isinstance(call.func, cst.Attribute) and call.func.attr.value == "c_if"):
            return None
        inner = call.func.value
        if not (isinstance(inner, cst.Call) and isinstance(inner.func, cst.Attribute)):
            return None
        receiver = inner.func.value
        if dotted(receiver) is None or len(call.args) != 2 \
                or any(a.keyword is not None or a.star for a in call.args):
            return None
        condition = cst.Tuple([cst.Element(call.args[0].value), cst.Element(call.args[1].value)])
        test = cst.Call(func=cst.Attribute(value=receiver.deep_clone(), attr=cst.Name("if_test")),
                        args=[cst.Arg(condition)])
        body = cst.IndentedBlock(body=[cst.SimpleStatementLine(
            body=[cst.Expr(inner)], trailing_whitespace=updated.trailing_whitespace)])
        self._add("change", "c_if", original.body[0],
                  "gate.c_if(reg, val) -> `with qc.if_test((reg, val)):` (c_if removed in 2.0)")
        return cst.With(items=[cst.WithItem(test)], body=body, leading_lines=updated.leading_lines)

    # ---------------------------------------------------------------- structure
    def leave_IndentedBlock(self, original, updated: cst.IndentedBlock):
        if not updated.body:
            return updated.with_changes(body=[cst.SimpleStatementLine([cst.Pass()])])
        return updated

    def leave_Module(self, original: cst.Module, updated: cst.Module) -> cst.Module:
        missing = []
        for module, name in self.needed:
            if name is None:
                if module in self.ctx.plain_modules or module in self.ctx.bound:
                    continue
                missing.append(f"import {module}")
            else:
                if name in self.ctx.bound:
                    continue
                missing.append(f"from {module} import {name}")
        if not missing:
            return updated
        new_lines = [cst.parse_statement(src + "\n") for src in missing]
        body = list(updated.body)
        idx = 0
        # keep module docstring and `from __future__` imports first
        while idx < len(body):
            stmt = body[idx]
            if isinstance(stmt, cst.SimpleStatementLine) and len(stmt.body) == 1:
                small = stmt.body[0]
                if isinstance(small, cst.Expr) and isinstance(small.value, cst.SimpleString) \
                        and idx == 0:
                    idx += 1
                    continue
                if isinstance(small, cst.ImportFrom) and small.module is not None \
                        and get_full_name_for_node(small.module) == "__future__":
                    idx += 1
                    continue
            break
        for module in missing:
            self.findings.append(Finding("change", "add-import", f"Added `{module}`", None,
                                         self.cell))
        return updated.with_changes(body=body[:idx] + new_lines + body[idx:])


# ======================================================================================
# Pass 3: residual legacy usages
# ======================================================================================


class ResidualScanner(cst.CSTVisitor):
    METADATA_DEPENDENCIES = (PositionProvider,)

    def __init__(self, ctx: Context, dropped_manual: dict[str, str], findings: list[Finding],
                 cell: int | None = None) -> None:
        super().__init__()
        self.ctx = ctx
        self.dropped_manual = dropped_manual
        self.findings = findings
        self.cell = cell
        self._seen: set[tuple[str, int]] = set()

    def _report(self, rule: str, node: cst.CSTNode, message: str) -> None:
        line = self.get_metadata(PositionProvider, node).start.line
        if (rule, line) in self._seen:
            return
        self._seen.add((rule, line))
        self.findings.append(Finding("manual", rule, message + " (line in migrated output)",
                                     line, self.cell))

    def visit_Import(self, node) -> bool:
        return False

    def visit_ImportFrom(self, node) -> bool:
        return False

    def visit_Name(self, node: cst.Name) -> None:
        if node.value in self.dropped_manual:
            self._report("legacy-usage", node,
                         f"`{node.value}` is no longer available: {self.dropped_manual[node.value]}")

    def visit_Call(self, node: cst.Call) -> None:
        if isinstance(node.func, cst.Attribute) and node.func.attr.value == "c_if":
            self._report("c_if", node, "c_if() could not be converted automatically; rewrite it "
                                       "with `with qc.if_test((creg, value)):`")
        for arg in node.args:
            if arg.keyword is not None and arg.keyword.value in rules.REMOVED_TRANSPILE_KWARGS:
                self._report("removed-kwarg", arg,
                             rules.REMOVED_TRANSPILE_KWARGS[arg.keyword.value])
