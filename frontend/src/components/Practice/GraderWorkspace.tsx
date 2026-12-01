import React, { useState } from 'react';
import {
  CheckCircle2,
  Download,
  Eye,
  EyeOff,
  GitCompare,
  Lightbulb,
  Lock,
  Play,
  RotateCcw,
  Terminal,
  XCircle,
} from 'lucide-react';
import { api } from '../../api/client';
import { useLanguage } from '../../i18n/LanguageContext';
import type { CodingChallenge, GradeResponse } from '../../types';
import { buildChallengeNotebook, downloadNotebookFile } from '../../utils/notebookExport';
import { usePedagogyState } from '../../utils/pedagogyStore';
import { CodeDiffView } from '../Editor/CodeDiffView';
import { QuantumCodeEditor } from '../Editor/QuantumCodeEditor';
import { RichText } from '../Math/MathBlock';

interface SandboxOut {
  success: boolean;
  stdout: string;
  stderr: string;
  execution_ms: number;
}

interface GraderWorkspaceProps {
  challenge: CodingChallenge;
  onSubmissionSaved?: () => void;
  userId?: number | string;
}

export const GraderWorkspace: React.FC<GraderWorkspaceProps> = ({
  challenge,
  onSubmissionSaved,
  userId,
}) => {
  const { lang, pick, t } = useLanguage();
  const {
    state: pedagogy,
    recordChallengeAttempt,
    recordChallengeHint,
    recordChallengeViewSolution,
  } = usePedagogyState(userId);

  const [code, setCode] = useState<string>(
    challenge.submission?.last_code || challenge.starter_code,
  );
  const [grading, setGrading] = useState<boolean>(false);
  const [runningSandbox, setRunningSandbox] = useState<boolean>(false);
  const [result, setResult] = useState<GradeResponse | null>(null);
  const [sandboxOut, setSandboxOut] = useState<SandboxOut | null>(null);
  const [revealedHints, setRevealedHints] = useState<number>(0);
  const [solutionText, setSolutionText] = useState<string | null>(null);
  const [solutionError, setSolutionError] = useState<string | null>(null);
  const [showDiff, setShowDiff] = useState<boolean>(false);

  const [prevChallengeId, setPrevChallengeId] = useState<string>(challenge.id);
  if (prevChallengeId !== challenge.id) {
    setPrevChallengeId(challenge.id);
    setCode(challenge.submission?.last_code || challenge.starter_code);
    setResult(null);
    setSandboxOut(null);
    setRevealedHints(0);
    setSolutionText(null);
    setSolutionError(null);
    setShowDiff(false);
  }

  const meta = pedagogy.challengeMeta[challenge.id];
  const totalAttempts = Math.max(
    meta?.attempts ?? 0,
    challenge.submission?.attempts ?? 0,
    result ? 1 : 0,
  );
  const canViewSolution =
    totalAttempts >= 1 ||
    revealedHints >= 1 ||
    (meta?.hintsRevealed ?? 0) >= 1 ||
    Boolean(challenge.submission?.passed);

  const handleGrade = async () => {
    if (!code.trim() || grading) return;
    setGrading(true);
    setSandboxOut(null);
    try {
      const res = await api.gradeChallenge(challenge.id, code);
      setResult(res);
      recordChallengeAttempt(challenge.id, res.passed);
      onSubmissionSaved?.();
    } catch (err) {
      setResult({
        challenge_id: challenge.id,
        passed: false,
        passed_tests: 0,
        total_tests: challenge.milestones.length,
        results: [],
        stdout: '',
        stderr: String(err),
        execution_ms: 0,
        circuit_summary: null,
        submission: challenge.submission || {
          challenge_id: challenge.id,
          passed: false,
          passed_tests: 0,
          total_tests: challenge.milestones.length,
          attempts: 0,
          last_code: code,
          completed_at: null,
          updated_at: '',
        },
      });
    } finally {
      setGrading(false);
    }
  };

  const handleRunSandbox = async () => {
    if (!code.trim()) return;
    setRunningSandbox(true);
    try {
      const res = await api.runSandbox(code);
      setSandboxOut(res);
    } catch (err) {
      setSandboxOut({
        success: false,
        stdout: '',
        stderr: String(err),
        execution_ms: 0,
      });
    } finally {
      setRunningSandbox(false);
    }
  };

  const handleToggleSolution = async () => {
    if (!canViewSolution) return;
    if (solutionText !== null) {
      setSolutionText(null);
      setSolutionError(null);
      return;
    }
    setSolutionError(null);
    try {
      const res = await api.getChallengeSolution(challenge.id);
      recordChallengeViewSolution(challenge.id);
      setSolutionText(res.reference_solution);
    } catch (err) {
      setSolutionError(err instanceof Error ? err.message : String(err));
    }
  };

  const isPassed = result ? result.passed : Boolean(challenge.submission?.passed);

  return (
    <div className="card-panel" style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.5rem', alignItems: 'center' }}>
        <div style={{ display: 'flex', gap: '0.45rem', flexWrap: 'wrap', alignItems: 'center' }}>
          <span className="badge-chip">{challenge.track_id}</span>
          <span className="mini-tag">{challenge.difficulty}</span>
          <span className="mini-tag">
            {challenge.estimated_minutes} {t('minRead')}
          </span>
          {meta?.autonomousPass && (
            <span className="mastery-badge-l3 badge-chip">
              ★ {lang === 'es' ? 'Aprobado Autónomo' : 'Autonomous Pass'}
            </span>
          )}
        </div>
        <span className={isPassed ? 'impact-pill' : 'mini-tag'}>
          {isPassed ? `✓ ${t('passedLabel')}` : t('failedLabel')}
        </span>
      </div>

      <div>
        <h3 style={{ marginBottom: '0.4rem', fontSize: '1.18rem' }}>{pick(challenge.title)}</h3>
        <RichText text={pick(challenge.prompt)} />
      </div>

      <div style={{ background: 'var(--surface-alt)', padding: '0.85rem 1rem', borderRadius: 'var(--radius-sm)' }}>
        <strong style={{ fontSize: '0.86rem', display: 'block', marginBottom: '0.4rem' }}>
          {t('milestonesTitle')}:
        </strong>
        <ul style={{ margin: 0, paddingLeft: '1.25rem', fontSize: '0.88rem' }}>
          {challenge.milestones.map((m, idx) => (
            <li key={idx} style={{ marginBottom: '0.2rem' }}>
              <RichText text={pick(m)} inline />
            </li>
          ))}
        </ul>
      </div>

      <div className="lab-grid-2">
        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.6rem' }}>
          <QuantumCodeEditor
            ariaLabel={pick(challenge.title)}
            value={code}
            onChange={setCode}
            onRun={handleGrade}
            minHeight={310}
          />

          <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', alignItems: 'center' }}>
            <button type="button" className="btn-primary" onClick={handleGrade} disabled={grading}>
              <Play size={15} />
              {grading ? t('gradingBtn') : t('gradeCodeBtn')}
            </button>
            <button
              type="button"
              className="btn-secondary"
              onClick={handleRunSandbox}
              disabled={runningSandbox}
              title={
                lang === 'es'
                  ? 'Ejecutar libremente y ver prints / stdout en el Sandbox'
                  : 'Run freely and inspect prints / stdout in Sandbox'
              }
            >
              <Terminal size={14} />
              {runningSandbox
                ? lang === 'es'
                  ? 'Ejecutando...'
                  : 'Running...'
                : lang === 'es'
                  ? 'Probar / Print (Sandbox)'
                  : 'Test / Print (Sandbox)'}
            </button>
            <button
              type="button"
              className="btn-secondary"
              onClick={() => {
                setCode(challenge.starter_code);
                setResult(null);
                setSandboxOut(null);
              }}
            >
              <RotateCcw size={14} />
              {t('resetStarterBtn')}
            </button>
            <button
              type="button"
              className="btn-secondary"
              onClick={() => {
                const nb = buildChallengeNotebook({
                  challenge,
                  code,
                  lang,
                  gradeResult: result,
                });
                downloadNotebookFile(nb, `${challenge.id}.ipynb`);
              }}
              title={
                lang === 'es'
                  ? 'Descargar como Jupyter Notebook (.ipynb) con el reporte del grader'
                  : 'Download as Jupyter Notebook (.ipynb) with grader report'
              }
            >
              <Download size={14} />
              {lang === 'es' ? 'Exportar .ipynb' : 'Export .ipynb'}
            </button>
            {revealedHints < challenge.hints.length && (
              <button
                type="button"
                className="btn-secondary"
                onClick={() => {
                  const next = Math.min(challenge.hints.length, revealedHints + 1);
                  setRevealedHints(next);
                  recordChallengeHint(challenge.id, next);
                }}
              >
                <Lightbulb size={14} />
                {t('revealNextHintBtn')} ({revealedHints}/{challenge.hints.length})
              </button>
            )}
            {revealedHints > 0 && (
              <button
                type="button"
                className="icon-btn"
                onClick={() => setRevealedHints(0)}
              >
                {t('hideHintsBtn')}
              </button>
            )}
            <button
              type="button"
              className="btn-secondary"
              disabled={!canViewSolution}
              title={
                !canViewSolution
                  ? lang === 'es'
                    ? 'Fricción pedagógica: intenta verificar tu código o abre al menos 1 pista antes de ver la solución'
                    : 'Pedagogical friction: attempt grading once or reveal 1 hint before unlocking the reference solution'
                  : undefined
              }
              style={{ opacity: canViewSolution ? 1 : 0.6 }}
              onClick={handleToggleSolution}
            >
              {!canViewSolution ? (
                <Lock size={14} />
              ) : solutionText !== null ? (
                <EyeOff size={14} />
              ) : (
                <Eye size={14} />
              )}
              {solutionText !== null ? t('hideSolutionBtn') : t('showSolutionBtn')}
              {!canViewSolution &&
                (lang === 'es' ? ' (Intenta 1 vez o pide pista)' : ' (Try once or use hint)')}
            </button>
          </div>

          {solutionError && (
            <div role="alert" style={{ color: 'var(--rose)', fontSize: '0.86rem' }}>
              {solutionError}
            </div>
          )}

          {revealedHints > 0 && (
            <div className="callout-box" style={{ margin: 0 }}>
              <strong style={{ display: 'block', marginBottom: '0.35rem' }}>
                {t('hintsTitle')} ({revealedHints}/{challenge.hints.length})
              </strong>
              <ol style={{ margin: 0, paddingLeft: '1.25rem', fontSize: '0.88rem' }}>
                {challenge.hints.slice(0, revealedHints).map((h, i) => (
                  <li key={i} style={{ marginBottom: '0.25rem' }}>
                    <RichText text={pick(h)} inline />
                  </li>
                ))}
              </ol>
            </div>
          )}

          {solutionText !== null && (
            <div>
              <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', marginBottom: '0.5rem' }}>
                <button
                  type="button"
                  className="btn-secondary"
                  aria-pressed={showDiff}
                  onClick={() => setShowDiff((d) => !d)}
                >
                  <GitCompare size={14} />
                  {showDiff ? t('rawSolutionBtn') : t('diffSolutionBtn')}
                </button>
                <button
                  type="button"
                  className="btn-secondary"
                  onClick={() => setCode(solutionText)}
                >
                  {t('applySolutionBtn')}
                </button>
              </div>
              {showDiff ? (
                <CodeDiffView currentCode={code} referenceCode={solutionText} />
              ) : (
                <pre className="code-block">{solutionText}</pre>
              )}
            </div>
          )}
        </div>

        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }} aria-live="polite">
          <h4 style={{ margin: 0, fontSize: '1rem' }}>
            {lang === 'es' ? 'Resultados del Grader' : 'Grader Assertions'}
            {result ? ` (${result.passed_tests}/${result.total_tests} · ${result.execution_ms} ms)` : ''}
          </h4>

          {sandboxOut && (
            <div className="callout-box" style={{ margin: 0 }}>
              <strong style={{ display: 'block', marginBottom: '0.35rem', fontSize: '0.84rem' }}>
                Sandbox Output ({sandboxOut.execution_ms} ms):
              </strong>
              {sandboxOut.stdout ? (
                <pre className="code-block" style={{ margin: 0 }}>
                  {sandboxOut.stdout}
                </pre>
              ) : (
                <div style={{ fontSize: '0.82rem', color: 'var(--text-muted)' }}>
                  {lang === 'es'
                    ? 'Ejecución completada sin salida en stdout (añade print(...) para inspeccionar valores).'
                    : 'Execution finished with empty stdout (add print(...) to inspect values).'}
                </div>
              )}
              {sandboxOut.stderr && (
                <pre
                  className="code-block"
                  style={{ marginTop: '0.4rem', borderColor: 'var(--rose)', color: 'var(--rose)' }}
                >
                  {sandboxOut.stderr}
                </pre>
              )}
            </div>
          )}

          {result ? (
            <>
              <div style={{ display: 'grid', gap: '0.45rem' }}>
                {result.results.map((r, idx) => (
                  <div
                    key={idx}
                    className={`grader-test-row ${r.passed ? 'is-pass' : 'is-fail'}`}
                  >
                    <div style={{ display: 'flex', alignItems: 'center', gap: '0.45rem', fontWeight: 600 }}>
                      {r.passed ? (
                        <CheckCircle2 size={16} color="var(--emerald)" />
                      ) : (
                        <XCircle size={16} color="var(--rose)" />
                      )}
                      <span>{lang === 'es' ? r.name_es : r.name_en}</span>
                    </div>
                    {r.detail && (
                      <code style={{ fontSize: '0.78rem', color: 'var(--text-muted)' }}>
                        {r.detail}
                      </code>
                    )}
                  </div>
                ))}
              </div>

              {result.stdout && (
                <pre className="code-block" style={{ margin: 0 }}>
                  {result.stdout}
                </pre>
              )}

              {result.stderr && (
                <pre
                  className="code-block"
                  style={{ margin: 0, borderColor: 'var(--rose)', color: 'var(--rose)' }}
                >
                  {result.stderr}
                </pre>
              )}

              {result.circuit_summary && (
                <div>
                  <span className="badge-chip" style={{ marginBottom: '0.35rem', display: 'inline-block' }}>
                    Circuit: {result.circuit_summary.num_qubits} qubits · depth {result.circuit_summary.depth}
                  </span>
                  <pre className="code-block" style={{ margin: 0 }}>
                    {result.circuit_summary.ascii_diagram}
                  </pre>
                </div>
              )}
            </>
          ) : (
            <div className="callout-box" style={{ margin: 0 }}>
              <p style={{ margin: 0, fontSize: '0.9rem' }}>
                {lang === 'es'
                  ? 'Edita el código Python/Qiskit 2.x a la izquierda y pulsa "Verificar Código" para ejecutar pruebas unitarias cuánticas reales (Statevector, Operator o AerSimulator).'
                  : 'Edit the Python/Qiskit 2.x code on the left and click "Grade Code" to run real quantum unit checks (Statevector, Operator, or AerSimulator).'}
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
