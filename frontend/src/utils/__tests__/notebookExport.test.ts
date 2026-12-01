import { describe, expect, it } from 'vitest';
import type { CodingChallenge, GradeResponse } from '../../types';
import { buildChallengeNotebook, buildPortfolioNotebook } from '../notebookExport';
import type { VerifiablePortfolioBundle } from '../portfolioCertificate';

describe('Jupyter .ipynb notebook exporter', () => {
  it('builds a valid nbformat 4.5 notebook for Capstones and Coding Challenges with Grader report', () => {
    const challenge: CodingChallenge = {
      id: 'cap-qec-repetition',
      kind: 'capstone',
      track_id: 'spec-qec',
      lesson_id: 'qec-stabilizers-basics',
      difficulty: 'advanced',
      estimated_minutes: 25,
      title: { es: 'Repetición QEC', en: 'Bit-Flip QEC' },
      prompt: {
        es: 'Construye el código [[3,1,1]] de repetición.',
        en: 'Build the [[3,1,1]] bit-flip repetition circuit.',
      },
      milestones: [
        { es: 'Codificar estado lógico', en: 'Encode logical state' },
        { es: 'Medir síndromes de paridad', en: 'Measure parity syndromes' },
      ],
      starter_code: 'from qiskit import QuantumCircuit\nqc = QuantumCircuit(5, 2)\n',
      hints: [],
      submission: null,
    };

    const gradeResult: GradeResponse = {
      challenge_id: challenge.id,
      passed: true,
      passed_tests: 2,
      total_tests: 2,
      results: [
        { name_es: 'Codificación', name_en: 'Encoding', passed: true, detail: 'Fidelity 1.0' },
        { name_es: 'Síndrome', name_en: 'Syndrome', passed: true, detail: 'Syndromes exact' },
      ],
      stdout: 'OK',
      stderr: '',
      execution_ms: 420,
      circuit_summary: {
        num_qubits: 5,
        num_clbits: 2,
        depth: 6,
        gate_counts: { cx: 6 },
        ascii_diagram: '',
        openqasm3: '',
      },
      submission: {
        challenge_id: challenge.id,
        passed: true,
        passed_tests: 2,
        total_tests: 2,
        attempts: 1,
        last_code: 'qc = QuantumCircuit(5, 2)',
        completed_at: '2026-11-28T12:00:00Z',
        updated_at: '2026-11-28T12:00:00Z',
      },
    };

    const nb = buildChallengeNotebook({
      challenge,
      code: 'from qiskit import QuantumCircuit\nqc = QuantumCircuit(5, 2)\nqc.cx(0, 1)\n',
      lang: 'en',
      gradeResult,
    });

    expect(nb.nbformat).toBe(4);
    expect(nb.nbformat_minor).toBe(5);
    expect(nb.cells).toHaveLength(4);
    expect(nb.cells[0].cell_type).toBe('markdown');
    expect(nb.cells[0].source.join('')).toContain('Capstone Project');
    expect(nb.cells[2].cell_type).toBe('code');
    expect(nb.cells[2].source.join('')).toContain('qc.cx(0, 1)');
    expect(nb.cells[3].source.join('')).toContain('PASSED (2/2)');
  });

  it('builds a valid nbformat 4.5 notebook for Verifiable Portfolio bundles', () => {
    const bundle: VerifiablePortfolioBundle = {
      payload: {
        schema_version: 'quanta-atlas-portfolio-v1',
        issued_at: '2026-11-28T12:00:00Z',
        learner: {
          display_name: 'Ada Lovelace',
          username: 'ada',
          role: 'learner',
          cohort_name: 'Quantum 2026',
        },
        metrics: {
          lessons_completed: 12,
          lessons_total: 65,
          completion_percent: 18,
          avg_quiz_score: 92,
          exercises_passed: 8,
          exercises_total: 48,
          capstones_passed: 2,
          capstones_total: 22,
          autonomous_passes: 2,
          poe_missions_completed: 6,
          parsons_completed: 4,
          misconceptions_resolved: 3,
        },
        completed_tracks: [],
        passed_exams: [
          { track_id: 'core-pre0', best_score: 95, passed_at: '2026-11-28T10:00:00Z' },
        ],
      },
      canonicalJson: '{}',
      algorithm: 'SHA-256',
      digest: 'abc123def456',
    };

    const nb = buildPortfolioNotebook({ bundle, lang: 'es' });
    expect(nb.nbformat).toBe(4);
    expect(nb.cells).toHaveLength(3);
    expect(nb.cells[0].source.join('')).toContain('Ada Lovelace');
    expect(nb.cells[0].source.join('')).toContain('abc123def456');
    expect(nb.cells[1].source.join('')).toContain('core-pre0');
    expect(nb.cells[2].cell_type).toBe('code');
  });
});
