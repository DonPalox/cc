import React from 'react';
import { AlertCircle, ArrowRight, CheckCircle2 } from 'lucide-react';
import { useLanguage } from '../../i18n/LanguageContext';
import { MISCONCEPTION_CATALOG, type MisconceptionRecord } from '../../utils/pedagogyStore';

interface MisconceptionsPanelProps {
  misconceptions: Record<string, MisconceptionRecord>;
  onSelectLesson: (lessonId: string) => void;
}

export const MisconceptionsPanel: React.FC<MisconceptionsPanelProps> = ({
  misconceptions,
  onSelectLesson,
}) => {
  const { lang, pick } = useLanguage();
  const entries = Object.values(misconceptions).filter((m) => MISCONCEPTION_CATALOG[m.tag]);

  if (entries.length === 0) return null;

  const active = entries.filter((m) => !m.resolved);
  const resolved = entries.filter((m) => m.resolved);

  return (
    <section
      className="card-panel"
      style={{
        marginBottom: '1.5rem',
        borderColor:
          active.length > 0
            ? 'color-mix(in srgb, var(--amber) 45%, var(--border))'
            : 'color-mix(in srgb, var(--emerald) 45%, var(--border))',
      }}
    >
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.5rem', marginBottom: '0.75rem' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <AlertCircle size={18} color={active.length > 0 ? 'var(--amber)' : 'var(--emerald)'} />
          <h3 style={{ margin: 0, fontSize: '1.02rem' }}>
            {lang === 'es'
              ? 'Mapa Personal de Conceptos a Reforzar (Two-Tier Diagnostics)'
              : 'Personal Misconception & Remediation Map (Two-Tier Diagnostics)'}
          </h3>
        </div>
        <span className="badge-chip" style={{ fontFamily: 'var(--font-mono)' }}>
          {active.length} {lang === 'es' ? 'a reforzar' : 'to review'} · {resolved.length}{' '}
          {lang === 'es' ? 'superados' : 'resolved'}
        </span>
      </div>

      <div
        style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))',
          gap: '0.75rem',
        }}
      >
        {entries.map((rec) => {
          const cat = MISCONCEPTION_CATALOG[rec.tag];
          if (!cat) return null;
          return (
            <div
              key={rec.tag}
              style={{
                padding: '0.75rem 0.9rem',
                borderRadius: 'var(--radius-sm)',
                background: 'var(--surface-alt)',
                border: `1px solid ${rec.resolved ? 'var(--emerald)' : 'var(--amber)'}`,
                display: 'flex',
                flexDirection: 'column',
                justifyContent: 'space-between',
                gap: '0.5rem',
              }}
            >
              <div>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: '0.4rem', marginBottom: '0.25rem' }}>
                  <strong style={{ fontSize: '0.86rem', color: rec.resolved ? 'var(--emerald)' : 'var(--amber)' }}>
                    {rec.resolved && <CheckCircle2 size={13} style={{ verticalAlign: 'text-bottom', marginRight: '0.25rem' }} />}
                    {pick(cat.title)}
                  </strong>
                </div>
                <p style={{ margin: 0, fontSize: '0.8rem', color: 'var(--text-muted)' }}>
                  {pick(cat.summary)}
                </p>
              </div>
              <div style={{ display: 'flex', justifyContent: 'flex-end' }}>
                <button
                  type="button"
                  className="btn-secondary"
                  style={{ fontSize: '0.76rem', padding: '0.28rem 0.6rem' }}
                  onClick={() => onSelectLesson(cat.lessonId)}
                >
                  {lang === 'es' ? 'Repasar lección' : 'Review lesson'} ({cat.lessonId})
                  <ArrowRight size={12} />
                </button>
              </div>
            </div>
          );
        })}
      </div>
    </section>
  );
};
