"""qmigrate: Automatic AST-based migration & verification tool for Qiskit.

Migrates legacy Qiskit (<1.0) codebases, tutorials, and Jupyter notebooks
to modern Qiskit (1.x and 2.x) deterministically, while verifying execution.
"""

from __future__ import annotations

from .cli import main
from .engine import (
    MigrationResult,
    code_chunks,
    migrate_notebook_text,
    migrate_path,
    migrate_source,
)
from .transformer import Finding
from .verifier import (
    ExecutionCheck,
    VerificationReport,
    verify_circuit_equivalence,
    verify_file,
)

__version__ = "0.1.0"
__all__ = [
    "main",
    "migrate_source",
    "migrate_path",
    "migrate_notebook_text",
    "code_chunks",
    "verify_file",
    "verify_circuit_equivalence",
    "MigrationResult",
    "Finding",
    "ExecutionCheck",
    "VerificationReport",
]
