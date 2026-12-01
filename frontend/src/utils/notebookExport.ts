import type { CodingChallenge, GradeResponse, Lang } from '../types';
import type { VerifiablePortfolioBundle } from './portfolioCertificate';

export interface JupyterNotebookCell {
  cell_type: 'markdown' | 'code';
  metadata: Record<string, unknown>;
  source: string[];
  execution_count?: number | null;
  outputs?: unknown[];
}

export interface JupyterNotebook {
  cells: JupyterNotebookCell[];
  metadata: {
    kernelspec: {
      display_name: string;
      language: string;
      name: string;
    };
    language_info: {
      name: string;
      version: string;
    };
  };
  nbformat: number;
  nbformat_minor: number;
}

export function toSourceLines(text: string): string[] {
  const normalized = text.replace(/\r\n/g, '\n');
  if (!normalized) return [''];
  const rawLines = normalized.split('\n');
  return rawLines.map((line, idx) => (idx < rawLines.length - 1 ? `${line}\n` : line));
}

function makeMarkdownCell(md: string): JupyterNotebookCell {
  return {
    cell_type: 'markdown',
    metadata: {},
    source: toSourceLines(md),
  };
}

function makeCodeCell(code: string): JupyterNotebookCell {
  return {
    cell_type: 'code',
    execution_count: null,
    metadata: {},
    outputs: [],
    source: toSourceLines(code),
  };
}

function createNotebookBase(cells: JupyterNotebookCell[]): JupyterNotebook {
  return {
    cells,
    metadata: {
      kernelspec: {
        display_name: 'Python 3',
        language: 'python',
        name: 'python3',
      },
      language_info: {
        name: 'python',
        version: '3.12',
      },
    },
    nbformat: 4,
    nbformat_minor: 5,
  };
}

export function buildChallengeNotebook(opts: {
  challenge: CodingChallenge;
  code: string;
  lang: Lang;
  gradeResult?: GradeResponse | null;
}): JupyterNotebook {
  const { challenge, code, lang, gradeResult = null } = opts;
  const title = challenge.title[lang] || challenge.title.en;
  const prompt = challenge.prompt[lang] || challenge.prompt.en;
  const categoryLabel =
    challenge.kind === 'capstone'
      ? lang === 'es'
        ? 'Proyecto Capstone'
        : 'Capstone Project'
      : lang === 'es'
        ? 'Ejercicio Práctico'
        : 'Coding Exercise';

  const milestoneBullets = challenge.milestones
    .map((m, i) => `${i + 1}. ${m[lang] || m.en}`)
    .join('\n');

  const introMd = [
    `# QuantaAtlas · ${categoryLabel}: ${title}`,
    '',
    `- **ID**: \`${challenge.id}\``,
    `- **Track**: \`${challenge.track_id}\` · **${lang === 'es' ? 'Dificultad' : 'Difficulty'}**: \`${challenge.difficulty}\` · **${challenge.estimated_minutes} min**`,
    '',
    `## ${lang === 'es' ? 'Enunciado' : 'Problem Statement'}`,
    '',
    prompt,
    '',
    `## ${lang === 'es' ? 'Hitos evaluados' : 'Graded Milestones'}`,
    '',
    milestoneBullets,
  ].join('\n');

  const envCode = [
    '# QuantaAtlas Qiskit 2.x verification cell',
    'import numpy as np',
    'import qiskit',
    'import qiskit_aer',
    'print(f"qiskit={qiskit.__version__} | qiskit_aer={qiskit_aer.__version__} | numpy={np.__version__}")',
  ].join('\n');

  let reportMd: string;
  if (gradeResult) {
    const statusText = gradeResult.passed
      ? lang === 'es'
        ? 'APROBADO'
        : 'PASSED'
      : lang === 'es'
        ? 'REQUIERE AJUSTES'
        : 'NEEDS WORK';
    const testRows = gradeResult.results
      .map(
        (r) =>
          `| ${r.passed ? 'PASS' : 'FAIL'} | ${lang === 'es' ? r.name_es : r.name_en} | ${r.detail} |`,
      )
      .join('\n');
    const circuitInfo = gradeResult.circuit_summary
      ? `\n\n### ${lang === 'es' ? 'Resumen de Circuito' : 'Circuit Summary'}\n\n- Qubits: ${gradeResult.circuit_summary.num_qubits} | Clbits: ${gradeResult.circuit_summary.num_clbits} | Depth: ${gradeResult.circuit_summary.depth}`
      : '';
    reportMd = [
      `## ${lang === 'es' ? 'Reporte del Grader' : 'Grader Verification Report'}`,
      '',
      `- **${lang === 'es' ? 'Estado' : 'Status'}**: ${statusText} (${gradeResult.passed_tests}/${gradeResult.total_tests})`,
      `- **${lang === 'es' ? 'Tiempo de ejecución' : 'Execution Time'}**: ${gradeResult.execution_ms} ms`,
      '',
      testRows
        ? `| Status | Milestone | Detail |\n| --- | --- | --- |\n${testRows}`
        : '',
      circuitInfo,
    ]
      .filter(Boolean)
      .join('\n');
  } else {
    reportMd =
      lang === 'es'
        ? '## Reporte del Grader\n\nNotebook exportado antes de ejecutar el grader automático en QuantaAtlas.'
        : '## Grader Verification Report\n\nNotebook exported prior to running the automated grader in QuantaAtlas.';
  }

  return createNotebookBase([
    makeMarkdownCell(introMd),
    makeCodeCell(envCode),
    makeCodeCell(code),
    makeMarkdownCell(reportMd),
  ]);
}

export function buildPortfolioNotebook(opts: {
  bundle: VerifiablePortfolioBundle;
  lang: Lang;
}): JupyterNotebook {
  const { bundle, lang } = opts;
  const p = bundle.payload;
  const headerMd = [
    `# QuantaAtlas · ${lang === 'es' ? 'Portafolio Académico Verificable' : 'Verifiable Academic Portfolio'}`,
    '',
    `- **${lang === 'es' ? 'Estudiante' : 'Learner'}**: ${p.learner.display_name} (\`@${p.learner.username}\`)`,
    `- **${lang === 'es' ? 'Cohorte' : 'Cohort'}**: ${p.learner.cohort_name}`,
    `- **${lang === 'es' ? 'Emitido' : 'Issued At'}**: \`${p.issued_at}\``,
    `- **${bundle.algorithm} Digest**: \`${bundle.digest}\``,
    '',
    `## ${lang === 'es' ? 'Métricas Consolidadas' : 'Summary Metrics'}`,
    '',
    `| Metric | Value |`,
    `| --- | --- |`,
    `| Lessons | ${p.metrics.lessons_completed}/${p.metrics.lessons_total} (${p.metrics.completion_percent}%) |`,
    `| Quiz Avg | ${p.metrics.avg_quiz_score}% |`,
    `| Exercises | ${p.metrics.exercises_passed}/${p.metrics.exercises_total} |`,
    `| Capstones | ${p.metrics.capstones_passed}/${p.metrics.capstones_total} |`,
    `| Passed Exams | ${p.passed_exams.length} |`,
  ].join('\n');

  const tracksLines =
    p.completed_tracks.length > 0
      ? p.completed_tracks
          .map((tr) => `- \`${tr.id}\` · ${lang === 'es' ? tr.title_es : tr.title_en} (${tr.lessons_count} lessons)`)
          .join('\n')
      : lang === 'es'
        ? '_Aún sin tracks completados al 100%._'
        : '_No tracks completed at 100% yet._';

  const examsLines =
    p.passed_exams.length > 0
      ? p.passed_exams.map((ex) => `- \`${ex.track_id}\`: **${ex.best_score}%** (${ex.passed_at})`).join('\n')
      : lang === 'es'
        ? '_Aún sin exámenes de track aprobados._'
        : '_No passed track exams recorded yet._';

  const detailsMd = [
    `## ${lang === 'es' ? 'Tracks Completados' : 'Completed Tracks'}`,
    '',
    tracksLines,
    '',
    `## ${lang === 'es' ? 'Exámenes Aprobados' : 'Passed Track Exams'}`,
    '',
    examsLines,
  ].join('\n');

  const verifyCode = [
    'import hashlib, json',
    `expected_digest = "${bundle.digest}"`,
    `algorithm = "${bundle.algorithm}"`,
    `canonical_payload = json.dumps(${JSON.stringify(p, null, 2)})`,
    'print(f"QuantaAtlas Portfolio (@${p.learner.username}) | {algorithm}: {expected_digest}")'.replace(
      '${p.learner.username}',
      p.learner.username,
    ),
    'print("Lessons:", json.loads(canonical_payload)["metrics"]["lessons_completed"])',
  ].join('\n');

  return createNotebookBase([
    makeMarkdownCell(headerMd),
    makeMarkdownCell(detailsMd),
    makeCodeCell(verifyCode),
  ]);
}

export function downloadNotebookFile(notebook: JupyterNotebook, filename: string): void {
  const safeName = filename.endsWith('.ipynb') ? filename : `${filename}.ipynb`;
  const blob = new Blob([JSON.stringify(notebook, null, 2)], {
    type: 'application/x-ipynb+json',
  });
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = safeName;
  link.click();
  URL.revokeObjectURL(url);
}
