import React, { useEffect, useMemo, useState } from 'react';
import { Award, CheckCircle2, Clock, RefreshCw, ShieldCheck, XCircle } from 'lucide-react';
import { api } from '../../api/client';
import { useLanguage } from '../../i18n/LanguageContext';
import type {
  TrackExamGradeResponse,
  TrackExamPaper,
  TrackExamSummary,
} from '../../types';
import { deterministicShuffle, usePedagogyState } from '../../utils/pedagogyStore';
import { QuantumCodeEditor } from '../Editor/QuantumCodeEditor';
import { RichText } from '../Math/MathBlock';

interface TrackExamWorkspaceProps {
  initialTrackId?: string | null;
  userId?: number | string;
  onExamCompleted?: () => void;
  onSelectTrack?: (trackId: string | null) => void;
}

function formatTimer(seconds: number): string {
  const s = Math.max(0, Math.floor(seconds));
  const mm = Math.floor(s / 60);
  const ss = s % 60;
  return `${String(mm).padStart(2, '0')}:${String(ss).padStart(2, '0')}`;
}

export const TrackExamWorkspace: React.FC<TrackExamWorkspaceProps> = ({
  initialTrackId = null,
  userId,
  onExamCompleted,
  onSelectTrack,
}) => {
  const { lang, pick } = useLanguage();
  const { state: pedagogy, recordExamResult } = usePedagogyState(userId);

  const [exams, setExams] = useState<TrackExamSummary[]>([]);
  const [loadingList, setLoadingList] = useState<boolean>(true);
  const [listError, setListError] = useState<string>('');

  const [activeTrackId, setActiveTrackId] = useState<string | null>(initialTrackId);
  const [variantSeed, setVariantSeed] = useState<number>(0);
  const [paper, setPaper] = useState<TrackExamPaper | null>(null);
  const [loadingPaper, setLoadingPaper] = useState<boolean>(false);
  const [paperError, setPaperError] = useState<string>('');

  const [conceptualAnswers, setConceptualAnswers] = useState<Record<string, number>>({});
  const [tier2Answers, setTier2Answers] = useState<Record<string, number>>({});
  const [quantInputs, setQuantInputs] = useState<Record<string, string>>({});
  const [code, setCode] = useState<string>('');
  const [secondsLeft, setSecondsLeft] = useState<number>(0);
  const [submitting, setSubmitting] = useState<boolean>(false);
  const [result, setResult] = useState<TrackExamGradeResponse | null>(null);

  useEffect(() => {
    const controller = new AbortController();
    setLoadingList(true);
    setListError('');
    api
      .getTrackExams(controller.signal)
      .then((res) => {
        if (!controller.signal.aborted) {
          setExams(res.exams);
          setLoadingList(false);
        }
      })
      .catch((err) => {
        if (controller.signal.aborted || (err as { name?: string })?.name === 'AbortError') return;
        setListError(err instanceof Error ? err.message : String(err));
        setLoadingList(false);
      });
    return () => controller.abort();
  }, []);

  useEffect(() => {
    if (initialTrackId) {
      setActiveTrackId(initialTrackId);
    }
  }, [initialTrackId]);

  useEffect(() => {
    if (!activeTrackId) {
      setPaper(null);
      setResult(null);
      return;
    }
    const controller = new AbortController();
    setLoadingPaper(true);
    setPaperError('');
    setResult(null);
    setConceptualAnswers({});
    setTier2Answers({});
    setQuantInputs({});
    api
      .getTrackExamPaper(activeTrackId, variantSeed, controller.signal)
      .then((res) => {
        if (controller.signal.aborted) return;
        setPaper(res.exam);
        setCode(res.exam.coding_task.starter_code);
        setSecondsLeft(res.exam.duration_minutes * 60);
        setLoadingPaper(false);
      })
      .catch((err) => {
        if (controller.signal.aborted || (err as { name?: string })?.name === 'AbortError') return;
        setPaper(null);
        setPaperError(err instanceof Error ? err.message : String(err));
        setLoadingPaper(false);
      });
    return () => controller.abort();
  }, [activeTrackId, variantSeed]);

  useEffect(() => {
    if (!paper || result) return;
    const id = window.setInterval(() => {
      setSecondsLeft((prev) => (prev > 0 ? prev - 1 : 0));
    }, 1000);
    return () => window.clearInterval(id);
  }, [paper, result]);

  const examResultsMap = pedagogy.examResults ?? {};

  const resultByConceptualId = useMemo(() => {
    const map = new Map<string, TrackExamGradeResponse['conceptual_results'][number]>();
    for (const r of result?.conceptual_results ?? []) map.set(r.id, r);
    return map;
  }, [result]);

  const resultByQuantId = useMemo(() => {
    const map = new Map<string, TrackExamGradeResponse['quantitative_results'][number]>();
    for (const r of result?.quantitative_results ?? []) map.set(r.id, r);
    return map;
  }, [result]);

  const handleOpenExam = (trackId: string) => {
    setActiveTrackId(trackId);
    onSelectTrack?.(trackId);
  };

  const handleSubmitExam = async () => {
    if (!paper || submitting) return;
    setSubmitting(true);
    setPaperError('');
    const quantitative_answers: Record<string, number | null> = {};
    for (const nq of paper.quantitative_problems) {
      const raw = (quantInputs[nq.id] ?? '').trim();
      if (!raw) {
        quantitative_answers[nq.id] = null;
      } else {
        const parsed = Number(raw);
        quantitative_answers[nq.id] = Number.isFinite(parsed) ? parsed : null;
      }
    }
    try {
      const graded = await api.gradeTrackExam(paper.track_id, {
        variant_seed: paper.variant_seed,
        conceptual_answers: conceptualAnswers,
        tier2_answers: tier2Answers,
        quantitative_answers,
        code,
      });
      setResult(graded);
      recordExamResult(paper.track_id, graded.overall_score, graded.passed);
      onExamCompleted?.();
    } catch (err) {
      setPaperError(err instanceof Error ? err.message : String(err));
    } finally {
      setSubmitting(false);
    }
  };

  if (!activeTrackId) {
    return (
      <div style={{ display: 'grid', gap: '1rem' }}>
        <div className="callout-box" style={{ margin: 0 }}>
          <strong>
            {lang === 'es'
              ? 'Exámenes Integradores de Fase (Modo Sumativo Universitario)'
              : 'Summative Track Exams (University Closed-Book Assessment)'}
          </strong>
          <p style={{ margin: '0.35rem 0 0', fontSize: '0.9rem', color: 'var(--text-muted)' }}>
            {lang === 'es'
              ? 'Sin pistas ni acceso a soluciones. Cada examen evalúa 3 pilares ponderados: Teoría Two-Tier (45%), Cálculo Paramétrico Cuantitativo (25%) y Código Verificado en Vivo (30%). Nota mínima: 75%.'
              : 'Closed-book without hints or reference solutions. Each exam grades 3 weighted pillars: Two-Tier Theory (45%), Parametric Quantitative Problems (25%), and Live Verified Coding (30%). Passing score: 75%.'}
          </p>
        </div>

        {loadingList && (
          <p style={{ color: 'var(--text-muted)' }}>
            {lang === 'es' ? 'Cargando exámenes...' : 'Loading exams...'}
          </p>
        )}
        {listError && (
          <div className="callout-box" role="alert" style={{ color: 'var(--danger)' }}>
            {listError}
          </div>
        )}

        <div
          style={{
            display: 'grid',
            gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))',
            gap: '0.85rem',
          }}
        >
          {exams.map((ex) => {
            const rec = examResultsMap[ex.track_id];
            return (
              <div key={ex.id} className="card-panel" style={{ display: 'grid', gap: '0.6rem' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: '0.4rem' }}>
                  <span className="badge-chip">{ex.track_id}</span>
                  {rec ? (
                    <span
                      className="mini-tag"
                      style={{
                        borderColor: rec.passed ? 'var(--success)' : 'var(--warning)',
                        color: rec.passed ? 'var(--success)' : 'var(--warning)',
                        fontWeight: 700,
                      }}
                    >
                      {rec.passed ? '✓ ' : ''}
                      {lang === 'es' ? `Mejor: ${rec.bestScore}%` : `Best: ${rec.bestScore}%`}
                    </span>
                  ) : (
                    <span className="mini-tag">
                      {ex.duration_minutes} {lang === 'es' ? 'min' : 'min'}
                    </span>
                  )}
                </div>
                <strong style={{ fontSize: '0.96rem' }}>{pick(ex.title)}</strong>
                <div style={{ fontSize: '0.82rem', color: 'var(--text-muted)' }}>
                  {ex.conceptual_count} {lang === 'es' ? 'conceptuales' : 'conceptual'} ·{' '}
                  {ex.quantitative_count} {lang === 'es' ? 'numéricos' : 'numeric'} · 1{' '}
                  {lang === 'es' ? 'código en vivo' : 'live coding'}
                </div>
                <button
                  type="button"
                  className="btn-primary"
                  style={{ width: '100%' }}
                  onClick={() => handleOpenExam(ex.track_id)}
                >
                  <ShieldCheck size={15} />
                  {rec?.passed
                    ? lang === 'es'
                      ? 'Reintentar examen (nuevos parámetros)'
                      : 'Retake exam (fresh parameters)'
                    : lang === 'es'
                      ? 'Iniciar examen sumativo'
                      : 'Start summative exam'}
                </button>
              </div>
            );
          })}
        </div>
      </div>
    );
  }

  return (
    <div style={{ display: 'grid', gap: '1rem' }}>
      <div className="exam-banner">
        <div>
          <button
            type="button"
            className="btn-secondary"
            style={{ minHeight: '36px', padding: '0.3rem 0.7rem', fontSize: '0.82rem', marginBottom: '0.45rem' }}
            onClick={() => {
              setActiveTrackId(null);
              onSelectTrack?.(null);
            }}
          >
            ← {lang === 'es' ? 'Todos los exámenes' : 'All track exams'}
          </button>
          <h3 style={{ margin: 0 }}>{paper ? pick(paper.title) : activeTrackId}</h3>
        </div>

        <div style={{ display: 'flex', gap: '0.5rem', alignItems: 'center', flexWrap: 'wrap' }}>
          {paper && !result && (
            <button
              type="button"
              className="btn-secondary"
              style={{ minHeight: '38px', fontSize: '0.82rem' }}
              onClick={() => setVariantSeed((s) => s + 1)}
            >
              <RefreshCw size={14} />
              {lang === 'es' ? `Variante #${variantSeed + 1}` : `Variant #${variantSeed + 1}`}
            </button>
          )}
          {paper && (
            <span
              className="badge-chip"
              style={{
                fontFamily: 'var(--font-mono)',
                color: secondsLeft === 0 ? 'var(--danger)' : 'var(--accent)',
                borderColor: secondsLeft === 0 ? 'var(--danger)' : undefined,
              }}
            >
              <Clock size={13} style={{ marginRight: '0.3rem' }} />
              {secondsLeft === 0
                ? lang === 'es'
                  ? 'Tiempo agotado (00:00)'
                  : 'Time expired (00:00)'
                : formatTimer(secondsLeft)}
            </span>
          )}
        </div>
      </div>

      {loadingPaper && (
        <p style={{ color: 'var(--text-muted)' }}>
          {lang === 'es' ? 'Preparando examen...' : 'Preparing exam paper...'}
        </p>
      )}
      {paperError && (
        <div className="callout-box" role="alert" style={{ color: 'var(--danger)' }}>
          {paperError}
        </div>
      )}

      {paper && (
        <>
          {result && (
            <div
              className="card-panel"
              style={{
                borderLeft: `4px solid ${result.passed ? 'var(--success)' : 'var(--danger)'}`,
                display: 'grid',
                gap: '0.6rem',
              }}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.5rem' }}>
                <strong style={{ fontSize: '1.1rem', display: 'flex', alignItems: 'center', gap: '0.45rem', color: result.passed ? 'var(--success)' : 'var(--danger)' }}>
                  {result.passed ? <Award size={19} /> : <XCircle size={19} />}
                  {result.passed
                    ? lang === 'es'
                      ? `EXAMEN APROBADO: ${result.overall_score}%`
                      : `EXAM PASSED: ${result.overall_score}%`
                    : lang === 'es'
                      ? `NO APROBADO: ${result.overall_score}% (mínimo ${result.passing_score}%)`
                      : `NOT PASSED: ${result.overall_score}% (minimum ${result.passing_score}%)`}
                </strong>
                <button
                  type="button"
                  className="btn-secondary"
                  onClick={() => setVariantSeed((s) => s + 1)}
                >
                  <RefreshCw size={14} />
                  {lang === 'es' ? 'Nuevo intento con parámetros nuevos' : 'New attempt with fresh parameters'}
                </button>
              </div>
              <div style={{ display: 'flex', gap: '0.6rem', flexWrap: 'wrap' }}>
                <span className="mini-tag">
                  {lang === 'es' ? 'Parte I (Teoría 45%)' : 'Part I (Theory 45%)'}: {result.conceptual_score}%
                </span>
                <span className="mini-tag">
                  {lang === 'es' ? 'Parte II (Cálculo 25%)' : 'Part II (Numeric 25%)'}: {result.quantitative_score}%
                </span>
                <span className="mini-tag">
                  {lang === 'es' ? 'Parte III (Código 30%)' : 'Part III (Coding 30%)'}: {result.coding_score}%
                </span>
              </div>
            </div>
          )}

          {/* Part I: Conceptual */}
          <section className="card-panel" style={{ display: 'grid', gap: '1rem' }}>
            <h4 style={{ margin: 0 }}>
              {lang === 'es'
                ? 'Parte I (45%) · Dominio Conceptual y Diagnóstico Two-Tier'
                : 'Part I (45%) · Conceptual Mastery & Two-Tier Reasoning'}
            </h4>
            {paper.conceptual_questions.map((q, qIdx) => {
              const shuffledOpts = deterministicShuffle(
                q.options,
                `exam:${paper.id}:${q.id}:${paper.variant_seed}`,
              );
              const shuffledT2 = q.tier2_options
                ? deterministicShuffle(
                    q.tier2_options,
                    `exam-t2:${paper.id}:${q.id}:${paper.variant_seed}`,
                  )
                : [];
              const qRes = resultByConceptualId.get(q.id);
              const chosen1 = conceptualAnswers[q.id];
              const chosen2 = tier2Answers[q.id];

              return (
                <div key={q.id} style={{ paddingBottom: '0.9rem', borderBottom: '1px solid var(--border)' }}>
                  <div style={{ fontWeight: 700, marginBottom: '0.5rem' }}>
                    {qIdx + 1}. <RichText text={pick(q.prompt)} inline />
                  </div>
                  {shuffledOpts.map(({ item: opt, origIdx }) => {
                    const selected = chosen1 === origIdx;
                    let borderColor = 'var(--border)';
                    if (qRes) {
                      if (origIdx === qRes.correct_index) borderColor = 'var(--success)';
                      else if (selected) borderColor = 'var(--danger)';
                    }
                    return (
                      <label key={origIdx} className="quiz-option" style={{ borderColor }}>
                        <input
                          type="radio"
                          name={`exam-${q.id}`}
                          disabled={Boolean(result)}
                          checked={selected}
                          onChange={() =>
                            setConceptualAnswers((prev) => ({ ...prev, [q.id]: origIdx }))
                          }
                        />
                        <RichText text={pick(opt)} inline />
                      </label>
                    );
                  })}

                  {q.has_tier2 && q.tier2_prompt && (
                    <div
                      style={{
                        marginTop: '0.55rem',
                        marginLeft: '0.85rem',
                        padding: '0.65rem 0.85rem',
                        borderLeft: '3px solid var(--accent)',
                        background: 'var(--surface-alt)',
                      }}
                    >
                      <div style={{ fontWeight: 600, fontSize: '0.88rem', marginBottom: '0.4rem' }}>
                        <RichText text={pick(q.tier2_prompt)} inline />
                      </div>
                      {shuffledT2.map(({ item: opt2, origIdx: orig2 }) => {
                        const sel2 = chosen2 === orig2;
                        let b2 = 'var(--border)';
                        if (qRes && qRes.tier2_correct_index !== null) {
                          if (orig2 === qRes.tier2_correct_index) b2 = 'var(--success)';
                          else if (sel2) b2 = 'var(--danger)';
                        }
                        return (
                          <label key={orig2} className="quiz-option" style={{ borderColor: b2, fontSize: '0.86rem' }}>
                            <input
                              type="radio"
                              name={`exam-t2-${q.id}`}
                              disabled={Boolean(result)}
                              checked={sel2}
                              onChange={() =>
                                setTier2Answers((prev) => ({ ...prev, [q.id]: orig2 }))
                              }
                            />
                            <RichText text={pick(opt2)} inline />
                          </label>
                        );
                      })}
                    </div>
                  )}

                  {qRes && (
                    <div className="callout-box" style={{ marginTop: '0.55rem', marginBottom: 0 }}>
                      <RichText text={pick(qRes.explanation)} inline />
                    </div>
                  )}
                </div>
              );
            })}
          </section>

          {/* Part II: Quantitative */}
          <section className="card-panel" style={{ display: 'grid', gap: '0.9rem' }}>
            <h4 style={{ margin: 0 }}>
              {lang === 'es'
                ? 'Parte II (25%) · Cálculo Cuantitativo Paramétrico (Sin Opciones)'
                : 'Part II (25%) · Parametric Quantitative Problems (Open Numeric)'}
            </h4>
            {paper.quantitative_problems.map((nq, idx) => {
              const qRes = resultByQuantId.get(nq.id);
              return (
                <div key={nq.id} className="numeric-problem-card">
                  <div style={{ fontWeight: 600 }}>
                    {idx + 1}. <RichText text={pick(nq.prompt)} inline />
                  </div>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', flexWrap: 'wrap' }}>
                    <input
                      type="number"
                      step="any"
                      className="input-field"
                      disabled={Boolean(result)}
                      style={{ minWidth: '170px', width: '210px', fontFamily: 'var(--font-mono)' }}
                      placeholder={lang === 'es' ? 'Valor numérico...' : 'Numeric value...'}
                      value={quantInputs[nq.id] ?? ''}
                      onChange={(e) =>
                        setQuantInputs((prev) => ({ ...prev, [nq.id]: e.target.value }))
                      }
                    />
                    {nq.unit && <span className="mini-tag">{nq.unit}</span>}
                    <span style={{ fontSize: '0.78rem', color: 'var(--text-muted)' }}>
                      {lang === 'es' ? `Tolerancia: ±${nq.tolerance}` : `Tolerance: ±${nq.tolerance}`}
                    </span>
                  </div>
                  {qRes && (
                    <div
                      className="callout-box"
                      style={{
                        margin: 0,
                        borderLeftColor: qRes.passed ? 'var(--success)' : 'var(--danger)',
                      }}
                    >
                      <strong style={{ color: qRes.passed ? 'var(--success)' : 'var(--danger)' }}>
                        {qRes.passed
                          ? lang === 'es'
                            ? '✓ Correcto'
                            : '✓ Correct'
                          : lang === 'es'
                            ? `✗ Esperado: ${qRes.expected} ${qRes.unit}`
                            : `✗ Expected: ${qRes.expected} ${qRes.unit}`}
                      </strong>{' '}
                      <RichText text={pick(qRes.explanation)} inline />
                    </div>
                  )}
                </div>
              );
            })}
          </section>

          {/* Part III: Coding Task (Closed-book: NO hints, NO solution) */}
          <section className="card-panel" style={{ display: 'grid', gap: '0.85rem' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.5rem' }}>
              <h4 style={{ margin: 0 }}>
                {lang === 'es'
                  ? 'Parte III (30%) · Implementación en Vivo (Pistas y Solución Bloqueadas)'
                  : 'Part III (30%) · Live Implementation (Hints & Solution Locked)'}
              </h4>
              <span className="badge-chip">{paper.coding_task.difficulty}</span>
            </div>
            <div>
              <strong>{pick(paper.coding_task.title)}</strong>
              <div style={{ marginTop: '0.4rem', fontSize: '0.92rem' }}>
                <RichText text={pick(paper.coding_task.prompt)} />
              </div>
              <ul style={{ margin: '0.5rem 0 0', paddingLeft: '1.25rem', fontSize: '0.86rem', color: 'var(--text-muted)' }}>
                {paper.coding_task.milestones.map((m, mIdx) => (
                  <li key={mIdx}>
                    <RichText text={pick(m)} inline />
                  </li>
                ))}
              </ul>
            </div>

            <QuantumCodeEditor
              id={`exam-editor-${paper.id}`}
              ariaLabel={lang === 'es' ? 'Editor del examen integrador' : 'Summative exam code editor'}
              value={code}
              onChange={setCode}
              minHeight={260}
            />

            {result?.grade_response && (
              <div style={{ display: 'grid', gap: '0.5rem' }}>
                <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
                  {result.grade_response.results.map((r, rIdx) => (
                    <span
                      key={rIdx}
                      className="mini-tag"
                      style={{
                        borderColor: r.passed ? 'var(--success)' : 'var(--danger)',
                        color: r.passed ? 'var(--success)' : 'var(--danger)',
                      }}
                    >
                      {r.passed ? <CheckCircle2 size={12} /> : <XCircle size={12} />}{' '}
                      {lang === 'es' ? r.name_es : r.name_en}
                    </span>
                  ))}
                </div>
                {result.grade_response.stderr && (
                  <pre className="code-block" style={{ color: 'var(--danger)', borderColor: 'var(--danger)' }}>
                    {result.grade_response.stderr}
                  </pre>
                )}
              </div>
            )}
          </section>

          {!result && (
            <div style={{ display: 'flex', justifyContent: 'flex-end' }}>
              <button
                type="button"
                className="btn-primary"
                disabled={submitting}
                onClick={handleSubmitExam}
              >
                <ShieldCheck size={16} />
                {submitting
                  ? lang === 'es'
                    ? 'Calificando examen en servidor...'
                    : 'Grading exam on server...'
                  : lang === 'es'
                    ? 'Entregar y Calificar Examen Final'
                    : 'Submit & Grade Summative Exam'}
              </button>
            </div>
          )}
        </>
      )}
    </div>
  );
};
