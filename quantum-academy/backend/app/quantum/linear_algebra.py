"""NumPy-backed Linear Algebra Lab for Phase 0 foundations."""

from __future__ import annotations

import math
from typing import Any

import numpy as np
from pydantic import BaseModel, Field, model_validator


class ComplexEntry(BaseModel):
    re: float = 0.0
    im: float = 0.0

    @model_validator(mode="after")
    def _validate_finite(self) -> ComplexEntry:
        if not (math.isfinite(self.re) and math.isfinite(self.im)):
            raise ValueError("ComplexEntry components must be finite numbers")
        return self


class LinearAlgebraRequest(BaseModel):
    v1: list[ComplexEntry] = Field(min_length=2, max_length=8)
    v2: list[ComplexEntry] = Field(min_length=2, max_length=8)
    matrix: list[list[ComplexEntry]] | None = None


def _to_complex_vec(entries: list[ComplexEntry]) -> np.ndarray:
    return np.array([complex(e.re, e.im) for e in entries], dtype=np.complex128)


def _fmt_complex_list(arr: np.ndarray) -> list[dict[str, float]]:
    return [
        {
            "re": round(float(np.real(z)), 5),
            "im": round(float(np.imag(z)), 5),
            "abs": round(float(abs(z)), 5),
        }
        for z in arr.flatten()
    ]


def analyze_linear_algebra(req: LinearAlgebraRequest) -> dict[str, Any]:
    """Compute Dirac inner product, normalization, tensor product, and operator properties."""
    v1_raw = _to_complex_vec(req.v1)
    v2_raw = _to_complex_vec(req.v2)

    norm1 = float(np.linalg.norm(v1_raw))
    norm2 = float(np.linalg.norm(v2_raw))

    v1 = v1_raw / norm1 if norm1 > 1e-12 else v1_raw
    v2 = v2_raw / norm2 if norm2 > 1e-12 else v2_raw

    if len(v1) == len(v2):
        inner = complex(np.vdot(v1, v2))
        overlap_prob = float(abs(inner) ** 2)
        orthogonal = bool(abs(inner) < 1e-6 and norm1 > 1e-12 and norm2 > 1e-12)
    else:
        inner = complex(0.0, 0.0)
        overlap_prob = 0.0
        orthogonal = False

    tensor_vec = np.kron(v1, v2)

    matrix_analysis: dict[str, Any] | None = None
    if req.matrix is not None and len(req.matrix) > 0:
        rows = len(req.matrix)
        cols = len(req.matrix[0])
        if rows != cols or any(len(r) != cols for r in req.matrix):
            raise ValueError("Operator matrix must be square (N x N)")
        if rows > 8:
            raise ValueError("Maximum supported matrix dimension is 8x8")
        mat = np.array(
            [[complex(c.re, c.im) for c in row] for row in req.matrix],
            dtype=np.complex128,
        )
        identity = np.eye(rows, dtype=np.complex128)
        is_unitary = bool(np.allclose(mat.conj().T @ mat, identity, atol=1e-5))
        is_hermitian = bool(np.allclose(mat.conj().T, mat, atol=1e-5))
        trace = complex(np.trace(mat))
        det = complex(np.linalg.det(mat))
        eigvals = np.linalg.eigvals(mat)

        applied_state: list[dict[str, float]] | None = None
        applied_target: str | None = None
        if rows == len(v1):
            applied_state = _fmt_complex_list(mat @ v1)
            applied_target = "v1"
        elif rows == len(tensor_vec):
            applied_state = _fmt_complex_list(mat @ tensor_vec)
            applied_target = "tensor_product"

        matrix_analysis = {
            "dimension": rows,
            "is_unitary": is_unitary,
            "is_hermitian": is_hermitian,
            "trace": {"re": round(float(trace.real), 5), "im": round(float(trace.imag), 5)},
            "determinant": {"re": round(float(det.real), 5), "im": round(float(det.imag), 5)},
            "eigenvalues": _fmt_complex_list(eigvals),
            "applied_to_v1": applied_state,
            "applied_target": applied_target,
        }

    return {
        "v1_norm_raw": round(norm1, 5),
        "v2_norm_raw": round(norm2, 5),
        "v1_normalized": _fmt_complex_list(v1),
        "v2_normalized": _fmt_complex_list(v2),
        "inner_product": {
            "re": round(float(inner.real), 5),
            "im": round(float(inner.imag), 5),
        },
        "overlap_probability": round(overlap_prob, 5),
        "is_orthogonal": orthogonal,
        "tensor_product": _fmt_complex_list(tensor_vec),
        "matrix_analysis": matrix_analysis,
    }


_INV_SQRT2 = round(1.0 / math.sqrt(2.0), 6)

LINEAR_ALGEBRA_PRESETS: dict[str, dict[str, Any]] = {
    "hadamard_plus_one": {
        "id": "hadamard_plus_one",
        "title": {"es": "Hadamard sobre |+⟩ y |1⟩", "en": "Hadamard on |+⟩ and |1⟩"},
        "v1": [{"re": _INV_SQRT2, "im": 0.0}, {"re": _INV_SQRT2, "im": 0.0}],
        "v2": [{"re": 0.0, "im": 0.0}, {"re": 1.0, "im": 0.0}],
        "matrix": [
            [{"re": _INV_SQRT2, "im": 0.0}, {"re": _INV_SQRT2, "im": 0.0}],
            [{"re": _INV_SQRT2, "im": 0.0}, {"re": -_INV_SQRT2, "im": 0.0}],
        ],
    },
    "pauli_y_complex": {
        "id": "pauli_y_complex",
        "title": {"es": "Pauli-Y y Estados Complejos |+i⟩, |−i⟩", "en": "Pauli-Y & Complex |+i⟩, |−i⟩"},
        "v1": [{"re": _INV_SQRT2, "im": 0.0}, {"re": 0.0, "im": _INV_SQRT2}],
        "v2": [{"re": _INV_SQRT2, "im": 0.0}, {"re": 0.0, "im": -_INV_SQRT2}],
        "matrix": [
            [{"re": 0.0, "im": 0.0}, {"re": 0.0, "im": -1.0}],
            [{"re": 0.0, "im": 1.0}, {"re": 0.0, "im": 0.0}],
        ],
    },
    "cnot_4x4": {
        "id": "cnot_4x4",
        "title": {"es": "Operador CNOT (4×4) en |+⟩⊗|0⟩", "en": "CNOT (4×4) Operator on |+⟩⊗|0⟩"},
        "v1": [{"re": _INV_SQRT2, "im": 0.0}, {"re": _INV_SQRT2, "im": 0.0}],
        "v2": [{"re": 1.0, "im": 0.0}, {"re": 0.0, "im": 0.0}],
        "matrix": [
            [{"re": 1.0, "im": 0.0}, {"re": 0.0, "im": 0.0}, {"re": 0.0, "im": 0.0}, {"re": 0.0, "im": 0.0}],
            [{"re": 0.0, "im": 0.0}, {"re": 1.0, "im": 0.0}, {"re": 0.0, "im": 0.0}, {"re": 0.0, "im": 0.0}],
            [{"re": 0.0, "im": 0.0}, {"re": 0.0, "im": 0.0}, {"re": 0.0, "im": 0.0}, {"re": 1.0, "im": 0.0}],
            [{"re": 0.0, "im": 0.0}, {"re": 0.0, "im": 0.0}, {"re": 1.0, "im": 0.0}, {"re": 0.0, "im": 0.0}],
        ],
    },
    "non_unitary_projector": {
        "id": "non_unitary_projector",
        "title": {"es": "Proyector Hermítico |0⟩⟨0| (No Unitario)", "en": "Hermitian Projector |0⟩⟨0| (Non-Unitary)"},
        "v1": [{"re": _INV_SQRT2, "im": 0.0}, {"re": _INV_SQRT2, "im": 0.0}],
        "v2": [{"re": 1.0, "im": 0.0}, {"re": 0.0, "im": 0.0}],
        "matrix": [
            [{"re": 1.0, "im": 0.0}, {"re": 0.0, "im": 0.0}],
            [{"re": 0.0, "im": 0.0}, {"re": 0.0, "im": 0.0}],
        ],
    },
}
