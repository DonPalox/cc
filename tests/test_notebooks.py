"""Tests for Jupyter notebook migration and IPython magic preservation."""

import json

from qmigrate.engine import migrate_notebook_text


def test_migrate_notebook_with_magics():
    notebook_dict = {
        "cells": [
            {
                "cell_type": "code",
                "execution_count": 1,
                "metadata": {},
                "outputs": [{"output_type": "stream", "text": ["old output\n"]}],
                "source": [
                    "%matplotlib inline\n",
                    "%qiskit_job_watcher\n",
                    "from qiskit import QuantumCircuit, execute, Aer\n",
                ],
            },
            {
                "cell_type": "code",
                "execution_count": 2,
                "metadata": {},
                "outputs": [],
                "source": [
                    "qc = QuantumCircuit(2, 2)\n",
                    "qc.cnot(0, 1)\n",
                    "qc.measure([0, 1], [0, 1])\n",
                    "backend = Aer.get_backend('qasm_simulator')\n",
                    "job = execute(qc, backend, shots=100)\n",
                ],
            },
        ],
        "metadata": {},
        "nbformat": 4,
        "nbformat_minor": 5,
    }

    raw_json = json.dumps(notebook_dict)
    res = migrate_notebook_text(raw_json)
    assert res.changed

    migrated_nb = json.loads(res.migrated)
    cell0 = "".join(migrated_nb["cells"][0]["source"])
    cell1 = "".join(migrated_nb["cells"][1]["source"])

    # %matplotlib inline preserved
    assert "%matplotlib inline" in cell0
    # %qiskit_job_watcher removed as it comes from removed qiskit.tools.jupyter
    assert "%qiskit_job_watcher" not in cell0
    # imports updated
    assert "from qiskit import QuantumCircuit, transpile" in cell0
    assert "from qiskit_aer import Aer" in cell0

    # cell 1 updated with method rename and execute -> backend.run(transpile(...))
    assert "qc.cx(0, 1)" in cell1
    assert "backend.run(transpile(qc, backend), shots=100)" in cell1

    # outputs reset for modified cells
    assert migrated_nb["cells"][0]["outputs"] == []
    assert migrated_nb["cells"][0]["execution_count"] is None
