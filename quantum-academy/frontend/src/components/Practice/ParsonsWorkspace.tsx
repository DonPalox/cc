import React, { useMemo, useState } from 'react';
import { ArrowDown, ArrowUp, CheckCircle2, Code2, Plus, RotateCcw, Sparkles, X } from 'lucide-react';
import { PARSONS_ACTIVITIES, type ParsonsActivity } from '../../data/parsonsActivities';
import { useLanguage } from '../../i18n/LanguageContext';
import { deterministicShuffle, usePedagogyState } from '../../utils/pedagogyStore';
import { RichText } from '../Math/MathBlock';

interface ParsonsWorkspaceProps {
  lessonIdFilter?: string | null;
  userId?: number | string;
}

const SingleParsonsCard: React.FC<{
  activity: ParsonsActivity;
  completed: boolean;
  onComplete: (attempts: number) => void;
}> = ({ activity, completed, onComplete }) => {
  const { lang, pick } = useLanguage();

  const initialPool = useMemo(() => {
    const all = [...(activity.correctLines ?? []), ...(activity.distractorLines ?? [])];
    return deterministicShuffle(all, `parsons-pool:${activity.id}`).map((x) => x.item);
  }, [activity]);

  const [pool, setPool] = useState<string[]>(initialPool);
  const [tray, setTray] = useState<string[]>([]);
  const [selectedOptOrig, setSelectedOptOrig] = useState<number | null>(null);
  const [attempts, setAttempts] = useState<number>(0);
  const [feedback, setFeedback] = useState<{ ok: boolean; msg: string } | null>(null);

  const shuffledOpts = useMemo(
    () =>
      activity.options
        ? deterministicShuffle(activity.options, `parsons-opt:${activity.id}`)
        : [],
    [activity],
  );

  const moveFromPoolToTray = (line: string, idx: number) => {
    setPool((prev) => prev.filter((_, i) => i !== idx));
    setTray((prev) => [...prev, line]);
    setFeedback(null);
  };

  const removeFromTray = (line: string, idx: number) => {
    setTray((prev) => prev.filter((_, i) => i !== idx));
    setPool((prev) => [...prev, line]);
    setFeedback(null);
  };

  const moveInTray = (idx: number, dir: -1 | 1) => {
    const target = idx + dir;
    if (target < 0 || target >= tray.length) return;
    const copy = [...tray];
    const tmp = copy[idx];
    copy[idx] = copy[target];
    copy[target] = tmp;
    setTray(copy);
    setFeedback(null);
  };

  const resetPuzzle = () => {
    setPool(initialPool);
    setTray([]);
    setSelectedOptOrig(null);
    setFeedback(null);
  };

  const checkAnswer = () => {
    const nextAttempts = attempts + 1;
    setAttempts(nextAttempts);

    if (activity.kind === 'parsons') {
      const targetLines = activity.correctLines ?? [];
      const isMatch =
        tray.length === targetLines.length &&
        tray.every((l, i) => l.trim() === targetLines[i].trim());
      if (isMatch) {
        setFeedback({
          ok: true,
          msg: pick(activity.explanation),
        });
        onComplete(nextAttempts);
      } else {
        const hasDistractor = (activity.distractorLines ?? []).some((d) => tray.includes(d));
        setFeedback({
          ok: false,
          msg: hasDistractor
            ? lang === 'es'
              ? 'Tu solución incluye una línea distractora inválida. Retírala y verifica el orden causal.'
              : 'Your tray includes an invalid distractor line. Remove it and check the causal order.'
            : lang === 'es'
              ? `Orden o longitud incorrectos (${tray.length}/${targetLines.length} líneas). Revisa el flujo cuántico paso a paso.`
              : `Order or length mismatch (${tray.length}/${targetLines.length} lines). Check the step-by-step quantum flow.`,
        });
      }
      return;
    }

    // debug or predict
    if (selectedOptOrig === null) return;
    const isOk = selectedOptOrig === activity.correctOptionIndex;
    setFeedback({
      ok: isOk,
      msg: isOk
        ? pick(activity.explanation)
        : lang === 'es'
          ? 'Respuesta incorrecta. Analiza el estado o la firma de Qiskit 2.x e inténtalo de nuevo.'
          : 'Not quite. Inspect the state or Qiskit 2.x signature and try again.',
    });
    if (isOk) {
      onComplete(nextAttempts);
    }
  };

  const kindBadge =
    activity.kind === 'parsons'
      ? 'PARSONS PUZZLE'
      : activity.kind === 'debug'
        ? 'FIND THE BUG'
        : 'PREDICT OUTPUT';

  return (
    <div className="card-panel" style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.5rem' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', flexWrap: 'wrap' }}>
          <span className="badge-chip" style={{ fontFamily: 'var(--font-mono)' }}>
            {kindBadge}
          </span>
          <h4 style={{ margin: 0, fontSize: '1rem' }}>{pick(activity.title)}</h4>
        </div>
        {(completed || feedback?.ok) && (
          <span className="mastery-badge-l3 badge-chip">
            <CheckCircle2 size={13} style={{ verticalAlign: 'text-bottom', marginRight: '0.25rem' }} />
            {lang === 'es' ? 'Completado' : 'Completed'}
          </span>
        )}
      </div>

      <div style={{ fontSize: '0.88rem', color: 'var(--text-muted)' }}>
        <RichText text={pick(activity.prompt)} inline />
      </div>

      {activity.kind === 'parsons' ? (
        <div className="lab-grid-2" style={{ gap: '0.85rem' }}>
          {/* Scrambled Pool */}
          <div
            style={{
              padding: '0.75rem',
              borderRadius: 'var(--radius-sm)',
              background: 'var(--surface-alt)',
              border: '1px solid var(--border)',
              display: 'flex',
              flexDirection: 'column',
              gap: '0.45rem',
            }}
          >
            <strong style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>
              {lang === 'es'
                ? 'Banco de bloques (clic para añadir a tu solución):'
                : 'Block bank (click to append to your solution):'}
            </strong>
            {pool.length === 0 ? (
              <span style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>
                {lang === 'es' ? 'Banco vacío' : 'Pool empty'}
              </span>
            ) : (
              pool.map((line, idx) => (
                <button
                  key={`${idx}-${line}`}
                  type="button"
                  className="parsons-line-card"
                  style={{ textAlign: 'left', width: '100%' }}
                  onClick={() => moveFromPoolToTray(line, idx)}
                >
                  <code>{line}</code>
                  <Plus size={14} style={{ flexShrink: 0, color: 'var(--accent)' }} />
                </button>
              ))
            )}
          </div>

          {/* Target Solution Tray */}
          <div
            style={{
              padding: '0.75rem',
              borderRadius: 'var(--radius-sm)',
              background: 'var(--surface-alt)',
              border: '1px solid color-mix(in srgb, var(--accent) 40%, var(--border))',
              display: 'flex',
              flexDirection: 'column',
              gap: '0.45rem',
            }}
          >
            <strong style={{ fontSize: '0.8rem', color: 'var(--accent)' }}>
              {lang === 'es'
                ? `Tu secuencia ordenada (${tray.length}/${(activity.correctLines ?? []).length}):`
                : `Your ordered sequence (${tray.length}/${(activity.correctLines ?? []).length}):`}
            </strong>
            {tray.length === 0 ? (
              <span style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>
                {lang === 'es'
                  ? 'Haz clic en los bloques de la izquierda para ensamblar el código...'
                  : 'Click blocks on the left to assemble the code...'}
              </span>
            ) : (
              tray.map((line, idx) => (
                <div key={`${idx}-${line}`} className="parsons-line-card">
                  <code>
                    <span style={{ color: 'var(--text-muted)', marginRight: '0.5rem' }}>{idx + 1}.</span>
                    {line}
                  </code>
                  <div style={{ display: 'inline-flex', gap: '0.25rem', flexShrink: 0 }}>
                    <button
                      type="button"
                      className="icon-btn"
                      style={{ padding: '0.2rem 0.35rem' }}
                      disabled={idx === 0}
                      onClick={() => moveInTray(idx, -1)}
                      aria-label="Move up"
                    >
                      <ArrowUp size={12} />
                    </button>
                    <button
                      type="button"
                      className="icon-btn"
                      style={{ padding: '0.2rem 0.35rem' }}
                      disabled={idx === tray.length - 1}
                      onClick={() => moveInTray(idx, 1)}
                      aria-label="Move down"
                    >
                      <ArrowDown size={12} />
                    </button>
                    <button
                      type="button"
                      className="icon-btn"
                      style={{ padding: '0.2rem 0.35rem', color: 'var(--rose)' }}
                      onClick={() => removeFromTray(line, idx)}
                      aria-label="Remove line"
                    >
                      <X size={12} />
                    </button>
                  </div>
                </div>
              ))
            )}
          </div>
        </div>
      ) : (
        <div style={{ display: 'grid', gap: '0.65rem' }}>
          {activity.codeSnippet && <pre className="code-block">{activity.codeSnippet}</pre>}
          <div style={{ display: 'grid', gap: '0.4rem' }}>
            {shuffledOpts.map(({ item: opt, origIdx }) => (
              <button
                key={origIdx}
                type="button"
                className="btn-secondary"
                style={{
                  justifyContent: 'flex-start',
                  textAlign: 'left',
                  padding: '0.5rem 0.8rem',
                  fontSize: '0.84rem',
                  borderColor: selectedOptOrig === origIdx ? 'var(--accent)' : undefined,
                  background:
                    selectedOptOrig === origIdx
                      ? 'color-mix(in srgb, var(--accent) 14%, var(--surface))'
                      : undefined,
                }}
                onClick={() => {
                  setSelectedOptOrig(origIdx);
                  setFeedback(null);
                }}
              >
                <RichText text={pick(opt)} inline />
              </button>
            ))}
          </div>
        </div>
      )}

      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.5rem' }}>
        <div style={{ display: 'flex', gap: '0.5rem' }}>
          <button type="button" className="btn-primary" onClick={checkAnswer}>
            <Sparkles size={14} />
            {lang === 'es' ? 'Comprobar' : 'Verify'}
          </button>
          <button type="button" className="btn-secondary" onClick={resetPuzzle}>
            <RotateCcw size={14} />
            {lang === 'es' ? 'Reiniciar' : 'Reset'}
          </button>
        </div>
      </div>

      {feedback && (
        <div
          style={{
            padding: '0.7rem 0.9rem',
            borderRadius: 'var(--radius-sm)',
            fontSize: '0.85rem',
            border: `1px solid ${feedback.ok ? 'var(--emerald)' : 'var(--rose)'}`,
            background: feedback.ok
              ? 'color-mix(in srgb, var(--emerald) 10%, var(--surface))'
              : 'color-mix(in srgb, var(--rose) 10%, var(--surface))',
          }}
        >
          <strong style={{ color: feedback.ok ? 'var(--emerald)' : 'var(--rose)' }}>
            {feedback.ok
              ? lang === 'es'
                ? '✓ ¡Excelente! '
                : '✓ Spot on! '
              : lang === 'es'
                ? '✗ Revisa: '
                : '✗ Check: '}
          </strong>
          <RichText text={feedback.msg} inline />
        </div>
      )}
    </div>
  );
};

export const ParsonsWorkspace: React.FC<ParsonsWorkspaceProps> = ({
  lessonIdFilter = null,
  userId,
}) => {
  const { lang } = useLanguage();
  const { state: pedagogy, recordParsonsComplete } = usePedagogyState(userId);
  const [kindFilter, setKindFilter] = useState<'all' | 'parsons' | 'debug' | 'predict'>('all');

  const activities = useMemo(() => {
    return PARSONS_ACTIVITIES.filter((a) => {
      if (lessonIdFilter && a.lessonId !== lessonIdFilter) return false;
      if (kindFilter !== 'all' && a.kind !== kindFilter) return false;
      return true;
    });
  }, [lessonIdFilter, kindFilter]);

  if (activities.length === 0) return null;

  const completedCount = activities.filter((a) => pedagogy.parsonsProgress[a.id]?.completed).length;

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
      <div
        className="card-panel"
        style={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          flexWrap: 'wrap',
          gap: '0.75rem',
        }}
      >
        <div>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.45rem' }}>
            <Code2 size={18} style={{ color: 'var(--accent)' }} />
            <h3 style={{ margin: 0, fontSize: '1.05rem' }}>
              {lang === 'es'
                ? 'Escalera PRIMM · Puzzles de Parsons, Debug y Predicción'
                : 'PRIMM Scaffolded Ladder · Parsons Puzzles, Debug & Predict'}
            </h3>
          </div>
          <p style={{ margin: '0.25rem 0 0', fontSize: '0.84rem', color: 'var(--text-muted)' }}>
            {lang === 'es'
              ? 'Antes de escribir código desde cero, entrena la estructura causal de circuitos y encuentra errores típicos de fase y API Qiskit 2.x.'
              : 'Before writing code from scratch, master circuit causal structure and spot common phase and Qiskit 2.x API bugs.'}
          </p>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', flexWrap: 'wrap' }}>
          <span className="badge-chip" style={{ fontFamily: 'var(--font-mono)' }}>
            {completedCount}/{activities.length} {lang === 'es' ? 'resueltos' : 'solved'}
          </span>
          {!lessonIdFilter && (
            <select
              className="input-field"
              style={{ fontSize: '0.82rem', padding: '0.3rem 0.55rem' }}
              value={kindFilter}
              onChange={(e) => setKindFilter(e.target.value as typeof kindFilter)}
            >
              <option value="all">{lang === 'es' ? 'Todos los tipos' : 'All types'}</option>
              <option value="parsons">Parsons Puzzles</option>
              <option value="debug">Find the Bug</option>
              <option value="predict">Predict Output</option>
            </select>
          )}
        </div>
      </div>

      <div style={{ display: 'grid', gap: '0.9rem' }}>
        {activities.map((act) => (
          <SingleParsonsCard
            key={act.id}
            activity={act}
            completed={Boolean(pedagogy.parsonsProgress[act.id]?.completed)}
            onComplete={(att) => recordParsonsComplete(act.id, att)}
          />
        ))}
      </div>
    </div>
  );
};
