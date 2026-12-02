import React, { useState } from 'react';
import { CheckCircle2, Trash2 } from 'lucide-react';
import { useLanguage } from '../../i18n/LanguageContext';
import type { MicroLesson } from '../../types';
import { deterministicShuffle } from '../../utils/pedagogyStore';
import { MathBlock, RichText } from '../Math/MathBlock';

interface MicroLessonCardProps {
  ml: MicroLesson;
  onDelete?: (id: string) => void;
}

export const MicroLessonCard: React.FC<MicroLessonCardProps> = ({ ml, onDelete }) => {
  const { lang, pick, t } = useLanguage();
  const [answers, setAnswers] = useState<Record<string, number>>({});
  const [submitted, setSubmitted] = useState<boolean>(false);

  const quiz = ml.quiz || [];
  const correctCount = quiz.filter((q) => answers[q.id] === q.correct_index).length;

  return (
    <article className="card-panel">
      <div style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.5rem', marginBottom: '0.5rem', alignItems: 'center' }}>
        <div style={{ display: 'flex', gap: '0.45rem', flexWrap: 'wrap', alignItems: 'center' }}>
          <span className="badge-chip">{ml.specialization_id}</span>
          <span className="mini-tag">generated_by: {ml.generated_by}</span>
        </div>
        {onDelete && (
          <button
            type="button"
            className="icon-btn"
            style={{ color: 'var(--rose)' }}
            aria-label={`${t('deleteMicroBtn')} ${ml.id}`}
            onClick={() => onDelete(ml.id)}
          >
            <Trash2 size={14} />
            {t('deleteMicroBtn')}
          </button>
        )}
      </div>

      <h4 style={{ fontSize: '1.08rem', marginBottom: '0.5rem' }}>
        {lang === 'es' ? ml.title_es : ml.title_en}
      </h4>

      <RichText text={lang === 'es' ? ml.body_es : ml.body_en} />

      {ml.key_equations.map((eq, idx) => (
        <MathBlock key={idx} tex={eq} />
      ))}

      {quiz.length > 0 && (
        <div
          style={{
            marginTop: '1rem',
            paddingTop: '0.9rem',
            borderTop: '1px solid var(--border)',
          }}
        >
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.6rem', flexWrap: 'wrap', gap: '0.5rem' }}>
            <strong style={{ fontSize: '0.95rem' }}>
              {t('microQuizTitle')} ({quiz.length})
            </strong>
            {submitted && (
              <span className="impact-pill" style={{ display: 'inline-flex', alignItems: 'center', gap: '0.3rem' }}>
                <CheckCircle2 size={14} />
                {correctCount}/{quiz.length}
              </span>
            )}
          </div>

          {quiz.map((q, qIdx) => {
            const shuffled = deterministicShuffle(q.options, `ml:${ml.id}:${q.id}`);
            return (
              <div key={q.id} style={{ marginBottom: '0.9rem' }}>
                <p style={{ fontWeight: 600, fontSize: '0.9rem', margin: '0 0 0.45rem' }}>
                  {qIdx + 1}. <RichText text={pick(q.prompt)} inline />
                </p>
                {shuffled.map(({ item: opt, origIdx }) => {
                  const chosen = answers[q.id] === origIdx;
                  const isRight = origIdx === q.correct_index;
                  let borderColor = 'var(--border)';
                  if (submitted) {
                    if (isRight) borderColor = 'var(--emerald)';
                    else if (chosen) borderColor = 'var(--rose)';
                  }
                  return (
                    <label
                      key={origIdx}
                      className="quiz-option"
                      style={{ borderColor, fontSize: '0.86rem' }}
                    >
                      <input
                        type="radio"
                        name={`${ml.id}-${q.id}`}
                        checked={chosen}
                        onChange={() => setAnswers((prev) => ({ ...prev, [q.id]: origIdx }))}
                      />
                      <span>
                        <RichText text={pick(opt)} inline />
                      </span>
                    </label>
                  );
                })}
                {submitted && (
                  <div className="callout-box" style={{ marginTop: '0.35rem', fontSize: '0.84rem' }}>
                    <RichText text={pick(q.explanation)} inline />
                  </div>
                )}
              </div>
            );
          })}

          <button
            type="button"
            className="btn-secondary"
            style={{ fontSize: '0.84rem', padding: '0.45rem 0.9rem' }}
            onClick={() => setSubmitted(true)}
          >
            {t('microQuizCheckBtn')}
          </button>
        </div>
      )}
    </article>
  );
};
