import React, { useEffect, useRef, useState } from 'react';
import { Award, CheckCircle2, Download, FileCode2, Printer, ShieldCheck, X } from 'lucide-react';
import { useLanguage } from '../../i18n/LanguageContext';
import type { AuthUser, ProgressSummary, TrackSummary } from '../../types';
import { buildPortfolioNotebook, downloadNotebookFile } from '../../utils/notebookExport';
import type { PedagogyState } from '../../utils/pedagogyStore';
import {
  buildVerifiablePortfolio,
  type VerifiablePortfolioBundle,
} from '../../utils/portfolioCertificate';

interface PortfolioCertificateDialogProps {
  open: boolean;
  onClose: () => void;
  tracks: TrackSummary[];
  progress: ProgressSummary | null;
  pedagogy: PedagogyState;
  authUser?: AuthUser | null;
}

export const PortfolioCertificateDialog: React.FC<PortfolioCertificateDialogProps> = ({
  open,
  onClose,
  tracks,
  progress,
  pedagogy,
  authUser = null,
}) => {
  const { lang, t } = useLanguage();
  const dialogRef = useRef<HTMLDialogElement | null>(null);
  const closeBtnRef = useRef<HTMLButtonElement | null>(null);
  const [bundle, setBundle] = useState<VerifiablePortfolioBundle | null>(null);

  useEffect(() => {
    const el = dialogRef.current;
    if (!el) return;
    if (open && !el.open) {
      el.showModal();
      queueMicrotask(() => closeBtnRef.current?.focus());
    } else if (!open && el.open) {
      el.close();
    }
  }, [open]);

  // Fallback light-dismiss for browsers without native HTMLDialogElement closedby support (Safari)
  useEffect(() => {
    const el = dialogRef.current;
    if (!el || 'closedBy' in HTMLDialogElement.prototype) return;
    let pressedOutside = false;
    const isOutside = (ev: PointerEvent) => {
      const rect = el.getBoundingClientRect();
      return (
        ev.clientX < rect.left ||
        ev.clientX > rect.right ||
        ev.clientY < rect.top ||
        ev.clientY > rect.bottom
      );
    };
    const onPointerDown = (ev: PointerEvent) => {
      pressedOutside = isOutside(ev);
    };
    const onPointerUp = (ev: PointerEvent) => {
      if (pressedOutside && isOutside(ev) && el.open) {
        el.close('backdrop');
      }
      pressedOutside = false;
    };
    el.addEventListener('pointerdown', onPointerDown);
    el.addEventListener('pointerup', onPointerUp);
    return () => {
      el.removeEventListener('pointerdown', onPointerDown);
      el.removeEventListener('pointerup', onPointerUp);
    };
  }, []);

  useEffect(() => {
    if (!open) return;
    let active = true;
    void buildVerifiablePortfolio({
      tracks,
      progress,
      pedagogy,
      user: authUser,
    }).then((res) => {
      if (active) setBundle(res);
    });
    return () => {
      active = false;
    };
  }, [open, tracks, progress, pedagogy, authUser]);

  const handleDialogClose = () => {
    const el = dialogRef.current;
    if (el) {
      el.returnValue = '';
    }
    onClose();
  };

  const handleDownloadJson = () => {
    if (!bundle) return;
    const exported = {
      ...bundle.payload,
      verification: {
        algorithm: bundle.algorithm,
        digest: bundle.digest,
      },
    };
    const blob = new Blob([JSON.stringify(exported, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `quanta-atlas-portfolio-${bundle.payload.learner.username}.json`;
    link.click();
    URL.revokeObjectURL(url);
  };

  const metrics = bundle?.payload.metrics;

  return (
    <dialog
      ref={dialogRef}
      className="app-dialog app-dialog-wide certificate-dialog"
      aria-labelledby="portfolio-cert-title"
      {...({ closedby: 'any' } as Record<string, string>)}
      onClose={handleDialogClose}
    >
      <div className="dialog-header no-print">
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <Award size={19} color="var(--accent)" aria-hidden="true" />
          <h1 id="portfolio-cert-title" style={{ margin: 0, fontSize: '1.12rem' }}>
            {t('portfolioTitle')}
          </h1>
        </div>
        <button
          ref={closeBtnRef}
          type="button"
          className="icon-btn"
          aria-label={t('closeBtn')}
          onClick={() => dialogRef.current?.close('close')}
        >
          <X size={16} aria-hidden="true" />
        </button>
      </div>

      <div className="dialog-body">
        {bundle && metrics && (
          <div className="certificate-sheet">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', flexWrap: 'wrap', gap: '0.75rem', borderBottom: '1px solid var(--border)', paddingBottom: '0.85rem' }}>
              <div>
                <div style={{ fontSize: '0.76rem', fontWeight: 700, letterSpacing: '0.08em', textTransform: 'uppercase', color: 'var(--accent)' }}>
                  QuantaAtlas Quantum Computing Academy
                </div>
                <h2 style={{ margin: '0.25rem 0 0.15rem', fontSize: '1.35rem' }}>
                  {bundle.payload.learner.display_name} (@{bundle.payload.learner.username})
                </h2>
                <p style={{ margin: 0, color: 'var(--text-muted)', fontSize: '0.85rem' }}>
                  {t('portfolioSubtitle')}
                </p>
              </div>
              <div style={{ textAlign: 'right', fontSize: '0.8rem', color: 'var(--text-muted)', fontFamily: 'var(--font-mono)' }}>
                <div>{bundle.payload.issued_at.slice(0, 10)}</div>
                {bundle.payload.learner.cohort_name && (
                  <div>{lang === 'es' ? 'Cohorte' : 'Cohort'}: {bundle.payload.learner.cohort_name}</div>
                )}
              </div>
            </div>

            <div className="stats-ribbon" style={{ margin: '1rem 0' }}>
              <div className="stat-card">
                <span className="stat-label">{t('statsLessons')}</span>
                <span className="stat-value">
                  {metrics.lessons_completed}/{metrics.lessons_total} ({metrics.completion_percent}%)
                </span>
              </div>
              <div className="stat-card">
                <span className="stat-label">{t('statsExercises')}</span>
                <span className="stat-value">
                  {metrics.exercises_passed}/{metrics.exercises_total}
                </span>
              </div>
              <div className="stat-card">
                <span className="stat-label">{t('statsCapstones')}</span>
                <span className="stat-value">
                  {metrics.capstones_passed}/{metrics.capstones_total}
                </span>
              </div>
              <div className="stat-card">
                <span className="stat-label">
                  {lang === 'es' ? 'Autónomos / POE / PRIMM' : 'Autonomous / POE / PRIMM'}
                </span>
                <span className="stat-value">
                  {metrics.autonomous_passes} · {metrics.poe_missions_completed} · {metrics.parsons_completed}
                </span>
              </div>
            </div>

            <div style={{ display: 'grid', gap: '0.75rem' }}>
              <div>
                <strong style={{ fontSize: '0.88rem', display: 'block', marginBottom: '0.35rem' }}>
                  {lang === 'es' ? 'Tracks Completados al 100%' : '100% Completed Tracks'} ({bundle.payload.completed_tracks.length})
                </strong>
                {bundle.payload.completed_tracks.length === 0 ? (
                  <p style={{ margin: 0, color: 'var(--text-muted)', fontSize: '0.84rem' }}>
                    {lang === 'es'
                      ? 'Completa todas las lecciones de un track para emitir su insignia aquí.'
                      : 'Complete all lessons in a track to unlock its completion badge here.'}
                  </p>
                ) : (
                  <div style={{ display: 'flex', gap: '0.45rem', flexWrap: 'wrap' }}>
                    {bundle.payload.completed_tracks.map((tr) => (
                      <span key={tr.id} className="impact-pill">
                        <CheckCircle2 size={13} aria-hidden="true" />
                        {lang === 'es' ? tr.title_es : tr.title_en}
                      </span>
                    ))}
                  </div>
                )}
              </div>

              <div>
                <strong style={{ fontSize: '0.88rem', display: 'block', marginBottom: '0.35rem' }}>
                  {lang === 'es' ? 'Exámenes de Fase Aprobados' : 'Passed Summative Track Exams'} ({bundle.payload.passed_exams.length})
                </strong>
                {bundle.payload.passed_exams.length === 0 ? (
                  <p style={{ margin: 0, color: 'var(--text-muted)', fontSize: '0.84rem' }}>
                    {lang === 'es'
                      ? 'Aún no hay exámenes sumativos aprobados.'
                      : 'No passed summative track exams yet.'}
                  </p>
                ) : (
                  <div style={{ display: 'flex', gap: '0.45rem', flexWrap: 'wrap' }}>
                    {bundle.payload.passed_exams.map((ex) => (
                      <span key={ex.track_id} className="badge-chip">
                        {ex.track_id}: {ex.best_score}%
                      </span>
                    ))}
                  </div>
                )}
              </div>
            </div>

            <div
              className="callout-box"
              style={{
                marginTop: '1rem',
                marginBottom: 0,
                display: 'flex',
                flexDirection: 'column',
                gap: '0.25rem',
              }}
            >
              <strong style={{ display: 'inline-flex', alignItems: 'center', gap: '0.35rem', fontSize: '0.82rem' }}>
                <ShieldCheck size={14} color="var(--emerald)" aria-hidden="true" />
                {t('portfolioDigestLabel')} ({bundle.algorithm})
              </strong>
              <code
                data-testid="portfolio-digest"
                style={{
                  fontFamily: 'var(--font-mono)',
                  fontSize: '0.75rem',
                  wordBreak: 'break-all',
                  color: 'var(--text)',
                }}
              >
                {bundle.digest}
              </code>
            </div>
          </div>
        )}
      </div>

      <div className="dialog-footer no-print" style={{ justifyContent: 'space-between', flexWrap: 'wrap' }}>
        <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
          <button
            type="button"
            className="btn-primary"
            onClick={handleDownloadJson}
            disabled={!bundle}
          >
            <Download size={15} aria-hidden="true" />
            {t('portfolioDownloadJson')}
          </button>
          <button
            type="button"
            className="btn-secondary"
            onClick={() => {
              if (!bundle) return;
              const nb = buildPortfolioNotebook({ bundle, lang });
              downloadNotebookFile(
                nb,
                `quanta-atlas-portfolio-${bundle.payload.learner.username}.ipynb`,
              );
            }}
            disabled={!bundle}
          >
            <FileCode2 size={15} aria-hidden="true" />
            {t('portfolioDownloadNotebook')}
          </button>
          <button
            type="button"
            className="btn-secondary"
            onClick={() => window.print()}
            disabled={!bundle}
          >
            <Printer size={15} aria-hidden="true" />
            {t('portfolioPrintPdf')}
          </button>
        </div>
        <button
          type="button"
          className="btn-secondary"
          onClick={() => dialogRef.current?.close('close')}
        >
          {t('closeBtn')}
        </button>
      </div>
    </dialog>
  );
};
