"""Command Line Interface for qmigrate.

Commands:
  qmigrate scan <paths...>     Scan files/notebooks and report legacy Qiskit usages.
  qmigrate diff <paths...>     Display unified diffs of proposed migrations.
  qmigrate apply <paths...>    Apply migrations in-place (with optional backup).
  qmigrate verify <paths...>   Execute migrated code against modern Qiskit to verify fixes.
"""

from __future__ import annotations

import argparse
import difflib
import shutil
import sys
from collections.abc import Sequence
from pathlib import Path

from .engine import MigrationResult, migrate_path
from .verifier import find_legacy_python, verify_file

# Configure Windows console encoding safely
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
if sys.stderr and hasattr(sys.stderr, "reconfigure"):
    try:
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

# ANSI color helpers
USE_COLOR = sys.stdout.isatty() if sys.stdout else False


def color(text: str, code: str) -> str:
    return f"\033[{code}m{text}\033[0m" if USE_COLOR else text


def green(text: str) -> str:
    return color(text, "32")


def red(text: str) -> str:
    return color(text, "31")


def yellow(text: str) -> str:
    return color(text, "33")


def cyan(text: str) -> str:
    return color(text, "36")


def bold(text: str) -> str:
    return color(text, "1")


def collect_target_files(paths: Sequence[str | Path]) -> list[Path]:
    """Expand file and directory arguments into a sorted list of .py and .ipynb files."""
    files: set[Path] = set()
    for p_str in paths:
        p = Path(p_str)
        if not p.exists():
            print(yellow(f"Warning: path does not exist: {p}"), file=sys.stderr)
            continue
        if p.is_file():
            if p.suffix in {".py", ".ipynb"}:
                files.add(p.resolve())
        elif p.is_dir():
            for child in p.rglob("*"):
                # Skip hidden/virtualenv directories
                if any(part.startswith(".") or part in {"build", "dist", "__pycache__"} for part in child.parts):
                    continue
                if child.is_file() and child.suffix in {".py", ".ipynb"}:
                    files.add(child.resolve())
    return sorted(files)


# --------------------------------------------------------------------------------------
# Subcommand handlers
# --------------------------------------------------------------------------------------

EXIT_OK = 0
EXIT_FINDINGS = 1
EXIT_ERROR = 2


def _has_file_parse_error(res: MigrationResult) -> bool:
    return any(f.kind == "manual" and f.rule == "parse-error" and f.cell is None for f in res.findings)


def cmd_scan(args: argparse.Namespace) -> int:
    files = collect_target_files(args.paths)
    if not files:
        print("No Python (.py) or Jupyter notebook (.ipynb) files found to scan.")
        return EXIT_OK

    print(bold(f"\n[SCAN] Scanning {len(files)} file(s) for legacy Qiskit patterns...\n"))
    changed_count = 0
    manual_count = 0
    error_count = 0
    all_requires: set[str] = set()

    for path in files:
        rel = path.relative_to(Path.cwd()) if path.is_relative_to(Path.cwd()) else path
        try:
            res = migrate_path(path)
        except Exception as e:
            error_count += 1
            print(f"[{red('ERROR')}] {rel}: failed to parse ({e})")
            continue

        if _has_file_parse_error(res):
            error_count += 1

        all_requires.update(res.requires)

        if not res.changed and not res.manual:
            if args.verbose:
                print(f"[{green('OK')}] {rel}: up to date (no legacy patterns detected).")
            continue

        if res.changed:
            changed_count += 1
            print(f"[{yellow('MIGRATE')}] {bold(str(rel))}")
            for change in res.changes:
                loc = f" ({change.location()})" if change.location() != "-" else ""
                print(f"  * {cyan(change.rule)}: {change.message}{loc}")

        if res.manual:
            manual_count += 1
            print(f"[{red('MANUAL')}] {bold(str(rel))}")
            for man in res.manual:
                loc = f" ({man.location()})" if man.location() != "-" else ""
                print(f"  ! {red(man.rule)}: {man.message}{loc}")

    print("\n" + bold("=" * 60))
    print(bold("Scan Summary:"))
    print(f"  • Total files scanned: {len(files)}")
    print(f"  • Files auto-migratable: {yellow(str(changed_count))}")
    print(f"  • Files needing manual attention: {red(str(manual_count))}")
    if error_count:
        print(f"  • Files with read/parse errors: {red(str(error_count))}")

    if all_requires:
        print("\n" + bold("Required packages to install for modern Qiskit:"))
        print(f"  {cyan('pip install ' + ' '.join(sorted(all_requires)))}")

    if error_count > 0:
        return EXIT_ERROR
    return EXIT_FINDINGS if (changed_count > 0 or manual_count > 0) else EXIT_OK


def cmd_diff(args: argparse.Namespace) -> int:
    files = collect_target_files(args.paths)
    if not files:
        print("No files found.")
        return EXIT_OK

    has_diff = False
    error_count = 0
    for path in files:
        rel = path.relative_to(Path.cwd()) if path.is_relative_to(Path.cwd()) else path
        try:
            res = migrate_path(path)
        except Exception as e:
            error_count += 1
            print(f"[{red('ERROR')}] {rel}: failed to parse ({e})")
            continue
        if _has_file_parse_error(res):
            error_count += 1
            print(f"[{red('ERROR')}] {rel}: failed to parse")
            continue
        if not res.changed:
            continue

        has_diff = True
        print(bold(f"\n--- {rel} (original)\n+++ {rel} (migrated)"))
        orig_lines = res.original.splitlines(keepends=True)
        migr_lines = res.migrated.splitlines(keepends=True)
        diff = difflib.unified_diff(orig_lines, migr_lines, fromfile=f"a/{rel}", tofile=f"b/{rel}")

        for line in diff:
            if line.startswith("+"):
                sys.stdout.write(green(line))
            elif line.startswith("-"):
                sys.stdout.write(red(line))
            elif line.startswith("@"):
                sys.stdout.write(cyan(line))
            else:
                sys.stdout.write(line)

    if error_count > 0:
        return EXIT_ERROR
    return EXIT_FINDINGS if has_diff else EXIT_OK


def cmd_apply(args: argparse.Namespace) -> int:
    files = collect_target_files(args.paths)
    if not files:
        print("No files found.")
        return EXIT_OK

    applied_count = 0
    error_count = 0
    for path in files:
        rel = path.relative_to(Path.cwd()) if path.is_relative_to(Path.cwd()) else path
        try:
            res = migrate_path(path)
        except Exception as e:
            error_count += 1
            print(f"[{red('ERROR')}] {rel}: failed to parse ({e})")
            continue
        if _has_file_parse_error(res):
            error_count += 1
            print(f"[{red('ERROR')}] {rel}: failed to parse; skipped")
            continue
        if not res.changed:
            continue

        if args.backup:
            bak_path = path.with_suffix(path.suffix + ".bak")
            shutil.copy2(path, bak_path)
            print(f"  Backup created: {bak_path}")

        path.write_text(res.migrated, encoding="utf-8")
        applied_count += 1
        print(f"[{green('UPDATED')}] {rel}")

    print(bold(f"\nSuccessfully migrated {applied_count} file(s)."))
    return EXIT_ERROR if error_count > 0 else EXIT_OK


def cmd_verify(args: argparse.Namespace) -> int:
    files = collect_target_files(args.paths)
    if not files:
        print("No files found.")
        return EXIT_OK

    leg_py = args.legacy_python or find_legacy_python()
    print(bold(f"\n[VERIFY] Verifying {len(files)} file(s) under installed Qiskit runtime..."))
    if leg_py:
        print(f"  (Comparing against legacy environment: {cyan(str(leg_py))})")

    success_count = 0
    failed_count = 0
    error_count = 0

    for path in files:
        rel = path.relative_to(Path.cwd()) if path.is_relative_to(Path.cwd()) else path
        try:
            report = verify_file(path, legacy_python=leg_py, timeout=args.timeout)
        except Exception as e:
            error_count += 1
            print(f"\n[{red('ERROR')}] {bold(str(rel))}: failed to read/parse ({e})")
            continue

        if report.migrated_success and report.circuit_equivalent is not False:
            success_count += 1
            if report.is_fixed:
                status = green("PASS (FIXED)")
            elif report.status == "already_working":
                status = green("PASS (ALREADY WORKING)")
            else:
                status = green("PASS")
            print(f"\n[{status}] {bold(str(rel))} ({report.migrated_check.duration_s:.2f}s)")
            for note in report.notes or []:
                print(f"  [ok] {note}")
        else:
            failed_count += 1
            print(f"\n[{red('FAIL')}] {bold(str(rel))}")
            for note in report.notes or []:
                print(f"  [err] {note}")
            if report.migrated_check.error_summary:
                print(f"    {red(report.migrated_check.error_summary)}")

    print("\n" + bold("=" * 60))
    print(bold("Verification Summary:"))
    print(f"  * Passed: {green(str(success_count))}")
    print(f"  * Failed: {red(str(failed_count)) if failed_count else '0'}")
    if error_count:
        print(f"  * Errors: {red(str(error_count))}")

    if error_count > 0:
        return EXIT_ERROR
    return EXIT_FINDINGS if failed_count > 0 else EXIT_OK


# --------------------------------------------------------------------------------------
# Main CLI entrypoint
# --------------------------------------------------------------------------------------


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="qmigrate",
        description="qmigrate: Deterministic AST-based migration & verification tool for Qiskit 1.x/2.x.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # scan / check
    p_scan = subparsers.add_parser("scan", aliases=["check"], help="Scan files/notebooks for legacy Qiskit patterns.")
    p_scan.add_argument("paths", nargs="+", help="Files or directories to scan.")
    p_scan.add_argument("-v", "--verbose", action="store_true", help="Print all files including unchanged ones.")
    p_scan.set_defaults(func=cmd_scan)

    # diff
    p_diff = subparsers.add_parser("diff", help="Show unified diff of proposed migrations without writing to disk.")
    p_diff.add_argument("paths", nargs="+", help="Files or directories to diff.")
    p_diff.set_defaults(func=cmd_diff)

    # apply / migrate
    p_apply = subparsers.add_parser("apply", aliases=["migrate"], help="Apply migrations in-place to files.")
    p_apply.add_argument("paths", nargs="+", help="Files or directories to migrate.")
    p_apply.add_argument("--backup", action="store_true", help="Create .bak backup files before modifying.")
    p_apply.set_defaults(func=cmd_apply)

    # verify
    p_verify = subparsers.add_parser("verify", help="Execute migrated code against Qiskit runtime to verify execution.")
    p_verify.add_argument("paths", nargs="+", help="Files or directories to verify.")
    p_verify.add_argument("--legacy-python", help="Path to legacy Python executable (with Qiskit <1.0) for dual-testing.")
    p_verify.add_argument("--timeout", type=float, default=30.0, help="Per-file execution timeout in seconds (default: 30s).")
    p_verify.set_defaults(func=cmd_verify)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)
