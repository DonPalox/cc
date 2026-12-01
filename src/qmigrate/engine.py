"""High level API: migrate Python source files and Jupyter notebooks."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

import libcst as cst
from libcst.metadata import MetadataWrapper

from .rules import QISKIT_MAGICS
from .transformer import Context, ContextCollector, Finding, Migrator, ResidualScanner

MAGIC_LINE = re.compile(r"^(?P<indent>[ \t]*)(?P<magic>[%!].*)$")
MARKER = "pass  # __QMIGRATE_MAGIC_{}__"
MARKER_RE = re.compile(r"^(?P<indent>[ \t]*)pass  # __QMIGRATE_MAGIC_(?P<idx>\d+)__[ \t]*$")
NON_PYTHON_CELL_MAGICS = {"bash", "sh", "html", "javascript", "js", "latex", "markdown", "svg",
                          "writefile", "script", "perl", "ruby", "cmd", "powershell", "file"}


@dataclass
class MigrationResult:
    path: str | None
    original: str
    migrated: str
    findings: list[Finding] = field(default_factory=list)
    requires: set[str] = field(default_factory=set)

    @property
    def changed(self) -> bool:
        return self.original != self.migrated

    @property
    def manual(self) -> list[Finding]:
        return [f for f in self.findings if f.kind == "manual"]

    @property
    def changes(self) -> list[Finding]:
        return [f for f in self.findings if f.kind == "change"]


# --------------------------------------------------------------------------------------
# IPython magics: hide them from the Python parser and restore afterwards
# --------------------------------------------------------------------------------------


def mask_magics(code: str) -> tuple[str, list[str], bool]:
    """Replace IPython magic / shell lines with parseable markers.

    Returns (masked_code, original_magic_lines, is_python_cell).
    """
    lines = code.split("\n")
    first = lines[0].strip() if lines else ""
    if first.startswith("%%"):
        magic_name = first[2:].split()[0] if len(first) > 2 else ""
        if magic_name in NON_PYTHON_CELL_MAGICS:
            return code, [], False
    magics: list[str] = []
    out = []
    continuation = False
    for line in lines:
        m = MAGIC_LINE.match(line)
        if continuation or m:
            magics.append(line)
            indent = m.group("indent") if m else ""
            out.append(indent + MARKER.format(len(magics) - 1))
            continuation = line.rstrip().endswith("\\")
        else:
            out.append(line)
    return "\n".join(out), magics, True


def unmask_magics(code: str, magics: list[str]) -> str:
    out = []
    for line in code.split("\n"):
        m = MARKER_RE.match(line)
        if not m:
            out.append(line)
            continue
        original = magics[int(m.group("idx"))]
        stripped = original.strip()
        if stripped.lstrip("%").split(" ")[0] in QISKIT_MAGICS and not m.group("indent"):
            continue  # magic from the removed qiskit.tools.jupyter: drop the line
        out.append(original)
    return "\n".join(out)


def strip_magics_for_execution(code: str) -> str:
    """Used by the verifier: turn magics into `pass` so the cell runs as plain Python."""
    masked, _, is_python = mask_magics(code)
    if not is_python:
        return ""
    return masked


# --------------------------------------------------------------------------------------
# Core
# --------------------------------------------------------------------------------------


def _migrate_modules(modules: list[cst.Module | None], cells: list[int | None]):
    ctx = Context()
    for mod in modules:
        if mod is not None:
            mod.visit(ContextCollector(ctx))

    findings: list[Finding] = []
    requires: set[str] = set()
    dropped_manual: dict[str, str] = {}
    if "qiskit" in ctx.star_modules and "IBMQ" in ctx.star_names_used:
        dropped_manual["IBMQ"] = ("qiskit.IBMQ is retired; use "
                                  "qiskit_ibm_runtime.QiskitRuntimeService.")

    migrated: list[cst.Module | None] = []
    for mod, cell in zip(modules, cells, strict=True):
        if mod is None:
            migrated.append(None)
            continue
        migrator = Migrator(ctx, findings, requires, cell)
        migrator.dropped_manual = dropped_manual  # shared across notebook cells
        migrated.append(MetadataWrapper(mod).visit(migrator))

    for mod, cell in zip(migrated, cells, strict=True):
        if mod is not None:
            MetadataWrapper(mod).visit(ResidualScanner(ctx, dropped_manual, findings, cell))
    return migrated, findings, requires, ctx


def migrate_source(code: str, path: str | None = None) -> MigrationResult:
    try:
        module = cst.parse_module(code)
    except cst.ParserSyntaxError as exc:
        return MigrationResult(path, code, code, [Finding("manual", "parse-error",
                                                          f"Could not parse file: {exc}")])
    migrated, findings, requires, ctx = _migrate_modules([module], [None])
    new_code = migrated[0].code
    if not ctx.uses_qiskit:
        new_code = code
    return MigrationResult(path, code, new_code, findings, requires)


def migrate_notebook_text(text: str, path: str | None = None) -> MigrationResult:
    nb = json.loads(text)
    if not isinstance(nb, dict) or not isinstance(nb.get("cells", []), list):
        raise ValueError("Invalid notebook structure: expected a JSON object with a 'cells' list.")
    code_cells = [(i, c) for i, c in enumerate(nb.get("cells", [])) if c.get("cell_type") == "code"]

    modules: list[cst.Module | None] = []
    masks: list[list[str]] = []
    findings_pre: list[Finding] = []
    for i, cell in code_cells:
        src = cell.get("source", "")
        src = "".join(src) if isinstance(src, list) else src
        masked, magics, is_python = mask_magics(src)
        masks.append(magics)
        if not is_python:
            modules.append(None)
            continue
        try:
            modules.append(cst.parse_module(masked))
        except cst.ParserSyntaxError:
            modules.append(None)
            findings_pre.append(Finding("info", "parse-error", "Cell skipped: not valid Python.",
                                        None, i))

    cell_ids = [i for i, _ in code_cells]
    migrated, findings, requires, _ = _migrate_modules(modules, cell_ids)

    for (_i, cell), mod, magics in zip(code_cells, migrated, masks, strict=True):
        if mod is None:
            continue
        new_src = unmask_magics(mod.code, magics)
        old_src = cell.get("source", "")
        old_joined = "".join(old_src) if isinstance(old_src, list) else old_src
        if new_src != old_joined:
            cell["source"] = new_src.splitlines(keepends=True)
            # Old outputs belong to the legacy code: clear them to avoid confusion.
            cell["outputs"] = []
            cell["execution_count"] = None

    new_text = json.dumps(nb, indent=1, ensure_ascii=False) + "\n"
    original_norm = json.dumps(json.loads(text), indent=1, ensure_ascii=False) + "\n"
    if new_text == original_norm:
        new_text = text
    return MigrationResult(path, text, new_text, findings_pre + findings, requires)


def migrate_path(path: str | Path) -> MigrationResult:
    path = Path(path)
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".ipynb":
        return migrate_notebook_text(text, str(path))
    return migrate_source(text, str(path))


def code_chunks(path: str | Path, text: str | None = None) -> list[str]:
    """Executable chunks for verification: one per notebook code cell, or the whole file."""
    path = Path(path)
    text = path.read_text(encoding="utf-8") if text is None else text
    if path.suffix != ".ipynb":
        return [text]
    nb = json.loads(text)
    chunks = []
    for cell in nb.get("cells", []):
        if cell.get("cell_type") != "code":
            continue
        src = cell.get("source", "")
        src = "".join(src) if isinstance(src, list) else src
        chunks.append(strip_magics_for_execution(src))
    return chunks
