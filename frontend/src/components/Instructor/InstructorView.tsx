import React, { useCallback, useEffect, useRef, useState } from 'react';
import {
  AlertTriangle,
  Award,
  CheckCircle2,
  Download,
  FolderPlus,
  RefreshCw,
  UserCog,
  Users,
  X,
} from 'lucide-react';
import { api } from '../../api/client';
import { useLanguage } from '../../i18n/LanguageContext';
import type {
  CohortSummaryResponse,
  InstructorLearnerDetailResponse,
} from '../../types';
import { MISCONCEPTION_CATALOG, normalizePedagogyState } from '../../utils/pedagogyStore';

export const InstructorView: React.FC = () => {
  const { lang, pick, t } = useLanguage();
  const [data, setData] = useState<CohortSummaryResponse | null>(null);
  const [selectedCohortId, setSelectedCohortId] = useState<string>('');
  const [loading, setLoading] = useState<boolean>(true);
  const [errorMsg, setErrorMsg] = useState<string>('');

  const [showCreateCohort, setShowCreateCohort] = useState<boolean>(false);
  const [cohortName, setCohortName] = useState<string>('');
  const [cohortCode, setCohortCode] = useState<string>('');
  const [cohortDesc, setCohortDesc] = useState<string>('');
  const [cohortBusy, setCohortBusy] = useState<boolean>(false);
  const [cohortFeedback, setCohortFeedback] = useState<{ ok: boolean; msg: string } | null>(null);

  const detailDialogRef = useRef<HTMLDialogElement | null>(null);
  const detailAbortRef = useRef<AbortController | null>(null);
  const [detailLearnerId, setDetailLearnerId] = useState<string | null>(null);
  const [detailData, setDetailData] = useState<InstructorLearnerDetailResponse | null>(null);
  const [detailLoading, setDetailLoading] = useState<boolean>(false);
  const [detailError, setDetailError] = useState<string>('');

  const [manageRole, setManageRole] = useState<'learner' | 'instructor'>('learner');
  const [manageCohortId, setManageCohortId] = useState<string>('');
  const [resetPassword, setResetPassword] = useState<string>('');
  const [manageBusy, setManageBusy] = useState<boolean>(false);
  const [manageFeedback, setManageFeedback] = useState<{ ok: boolean; msg: string } | null>(null);

  const loadCohort = useCallback(async (cohortFilter?: string, signal?: AbortSignal) => {
    setLoading(true);
    setErrorMsg('');
    try {
      const res = await api.getInstructorCohort(cohortFilter || undefined, signal);
      setData(res);
    } catch (err) {
      if ((err as { name?: string })?.name === 'AbortError') return;
      setErrorMsg(String(err instanceof Error ? err.message : err));
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    const controller = new AbortController();
    void loadCohort(selectedCohortId, controller.signal);
    return () => controller.abort();
  }, [selectedCohortId, loadCohort]);

  useEffect(() => {
    return () => {
      detailAbortRef.current?.abort();
    };
  }, []);

  const openLearnerDetail = useCallback(async (userId: string) => {
    detailAbortRef.current?.abort();
    const controller = new AbortController();
    detailAbortRef.current = controller;
    setDetailLearnerId(userId);
    setDetailData(null);
    setDetailError('');
    setManageFeedback(null);
    setResetPassword('');
    setDetailLoading(true);
    if (detailDialogRef.current && !detailDialogRef.current.open) {
      detailDialogRef.current.showModal();
    }
    try {
      const detail = await api.getInstructorLearnerDetail(userId, controller.signal);
      if (controller.signal.aborted) return;
      setDetailData(detail);
      setManageRole(detail.learner.role === 'instructor' ? 'instructor' : 'learner');
      setManageCohortId(detail.learner.cohort_id ?? '');
    } catch (err) {
      if (controller.signal.aborted || (err as { name?: string })?.name === 'AbortError') return;
      setDetailError(err instanceof Error ? err.message : String(err));
    } finally {
      if (!controller.signal.aborted) {
        setDetailLoading(false);
      }
    }
  }, []);

  const handleDetailDialogClose = () => {
    detailAbortRef.current?.abort();
    detailAbortRef.current = null;
    const el = detailDialogRef.current;
    if (el) {
      el.returnValue = '';
    }
    setDetailLearnerId(null);
  };

  const handleCreateCohort = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    if (cohortBusy) return;
    setCohortBusy(true);
    setCohortFeedback(null);
    try {
      const created = await api.createCohort({
        name: cohortName.trim(),
        code: cohortCode.trim() || undefined,
        description: cohortDesc.trim() || undefined,
      });
      setCohortName('');
      setCohortCode('');
      setCohortDesc('');
      setShowCreateCohort(false);
      setCohortFeedback({
        ok: true,
        msg:
          lang === 'es'
            ? `Cohorte "${created.name}" creada. Código de invitación: ${created.code}`
            : `Cohort "${created.name}" created. Join code: ${created.code}`,
      });
      await loadCohort(selectedCohortId);
    } catch (err) {
      setCohortFeedback({
        ok: false,
        msg: err instanceof Error ? err.message : String(err),
      });
    } finally {
      setCohortBusy(false);
    }
  };

  const handleManageLearner = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    if (!detailData || manageBusy) return;
    setManageBusy(true);
    setManageFeedback(null);
    try {
      await api.manageInstructorLearner(detailData.learner.user_id, {
        role: manageRole,
        cohort_id: manageCohortId || null,
        reset_password: resetPassword.trim() ? resetPassword.trim() : undefined,
      });
      setResetPassword('');
      setManageFeedback({
        ok: true,
        msg: lang === 'es' ? 'Perfil actualizado.' : 'Learner profile updated.',
      });
      const updatedDetail = await api.getInstructorLearnerDetail(detailData.learner.user_id);
      setDetailData(updatedDetail);
      await loadCohort(selectedCohortId);
    } catch (err) {
      setManageFeedback({
        ok: false,
        msg: err instanceof Error ? err.message : String(err),
      });
    } finally {
      setManageBusy(false);
    }
  };

  const exportSuffix = selectedCohortId
    ? `&cohort_id=${encodeURIComponent(selectedCohortId)}`
    : '';

  if (loading && !data) {
    return (
      <div className="card-panel">
        <p style={{ margin: 0, color: 'var(--text-muted)' }}>
          {lang === 'es' ? 'Cargando analítica de cohorte...' : 'Loading cohort analytics...'}
        </p>
      </div>
    );
  }

  const parsedDetailPedagogy = detailData
    ? normalizePedagogyState(detailData.pedagogy as Record<string, unknown>)
    : null;
  const misconceptionsList = parsedDetailPedagogy
    ? Object.values(parsedDetailPedagogy.misconceptions)
    : [];
  const missionsCompletedCount = parsedDetailPedagogy
    ? Object.values(parsedDetailPedagogy.missions).filter(
        (m) => Boolean(m.completedAt) || (Boolean(m.verified) && Boolean(m.explainAck)),
      ).length
    : 0;
  const parsonsCompletedCount = parsedDetailPedagogy
    ? Object.values(parsedDetailPedagogy.parsonsProgress).filter((p) => p.completed).length
    : 0;

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.15rem' }}>
      <header
        className="card-panel"
        style={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'flex-start',
          flexWrap: 'wrap',
          gap: '0.9rem',
        }}
      >
        <div>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.35rem' }}>
            <Users size={20} color="var(--accent)" />
            <h2 style={{ margin: 0 }}>{t('instructorTitle')}</h2>
          </div>
          <p style={{ margin: 0, color: 'var(--text-muted)' }}>{t('instructorSubtitle')}</p>
        </div>

        <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', alignItems: 'center' }}>
          <button
            type="button"
            className="btn-secondary"
            onClick={() => setShowCreateCohort((v) => !v)}
          >
            <FolderPlus size={15} />
            {lang === 'es' ? 'Nueva cohorte' : 'New Cohort'}
          </button>
          <button
            type="button"
            className="btn-secondary"
            onClick={() => void loadCohort(selectedCohortId)}
            disabled={loading}
          >
            <RefreshCw size={15} />
            {lang === 'es' ? 'Actualizar' : 'Refresh'}
          </button>
          <a
            href={`/api/instructor/cohort/export?format=csv${exportSuffix}`}
            download="quanta-atlas-cohort.csv"
            className="btn-primary"
            style={{ textDecoration: 'none' }}
          >
            <Download size={15} />
            {t('instructorExportCsv')}
          </a>
          <a
            href={`/api/instructor/cohort/export?format=json${exportSuffix}`}
            download="quanta-atlas-cohort.json"
            className="btn-secondary"
            style={{ textDecoration: 'none' }}
          >
            <Download size={15} />
            {t('instructorExportJson')}
          </a>
        </div>
      </header>

      {data?.cohorts && (
        <section
          className="card-panel"
          style={{
            display: 'flex',
            flexWrap: 'wrap',
            justifyContent: 'space-between',
            alignItems: 'flex-end',
            gap: '0.85rem',
          }}
        >
          <div style={{ display: 'flex', flexDirection: 'column', gap: '0.3rem' }}>
            <label htmlFor="instructor-cohort-filter" style={{ fontWeight: 600, fontSize: '0.85rem' }}>
              {lang === 'es' ? 'Filtrar por cohorte / curso' : 'Filter by Cohort / Course'}
            </label>
            <select
              id="instructor-cohort-filter"
              className="input-field"
              value={selectedCohortId}
              onChange={(e) => setSelectedCohortId(e.target.value)}
            >
              <option value="">
                {lang === 'es' ? 'Todas las cohortes' : 'All Cohorts'}
              </option>
              <option value="unassigned">
                {lang === 'es' ? 'Sin cohorte asignada' : 'Unassigned Learners'}
              </option>
              {data.cohorts.map((c) => (
                <option key={c.id} value={c.id}>
                  {c.name} ({c.code}) · {c.member_count}
                </option>
              ))}
            </select>
          </div>

          {data.cohorts.length > 0 && (
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.45rem' }}>
              {data.cohorts.map((c) => (
                <button
                  key={c.id}
                  type="button"
                  className={selectedCohortId === c.id ? 'badge-chip' : 'mini-tag'}
                  style={{ cursor: 'pointer' }}
                  title={c.description || undefined}
                  onClick={() =>
                    setSelectedCohortId((prev) => (prev === c.id ? '' : c.id))
                  }
                >
                  {c.name} · <code>{c.code}</code> ({c.member_count})
                </button>
              ))}
            </div>
          )}
        </section>
      )}

      {showCreateCohort && (
        <section className="card-panel">
          <h3 style={{ marginTop: 0, fontSize: '1rem' }}>
            {lang === 'es' ? 'Crear cohorte de curso' : 'Create Course Cohort'}
          </h3>
          <form onSubmit={handleCreateCohort} style={{ display: 'grid', gap: '0.75rem', maxWidth: '540px' }}>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '0.25rem' }}>
              <label htmlFor="create-cohort-name" style={{ fontWeight: 600, fontSize: '0.85rem' }}>
                {lang === 'es' ? 'Nombre de la cohorte' : 'Cohort Name'} *
              </label>
              <input
                id="create-cohort-name"
                type="text"
                className="input-field"
                value={cohortName}
                onChange={(e) => setCohortName(e.target.value)}
                minLength={2}
                maxLength={120}
                required
              />
            </div>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '0.25rem' }}>
              <label htmlFor="create-cohort-code" style={{ fontWeight: 600, fontSize: '0.85rem' }}>
                {lang === 'es' ? 'Código de ingreso (opcional)' : 'Join Code (optional)'}
              </label>
              <p id="create-cohort-code-hint" className="field-hint">
                {lang === 'es'
                  ? '3–32 caracteres (A-Z, 0-9, _, -). Si se deja vacío se genera uno automáticamente.'
                  : '3–32 chars (A-Z, 0-9, _, -). Leave blank to auto-generate a code.'}
              </p>
              <input
                id="create-cohort-code"
                type="text"
                className="input-field"
                value={cohortCode}
                onChange={(e) => setCohortCode(e.target.value)}
                pattern="[A-Za-z0-9_-]{3,32}"
                maxLength={32}
                aria-describedby="create-cohort-code-hint"
              />
            </div>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '0.25rem' }}>
              <label htmlFor="create-cohort-desc" style={{ fontWeight: 600, fontSize: '0.85rem' }}>
                {lang === 'es' ? 'Descripción (opcional)' : 'Description (optional)'}
              </label>
              <input
                id="create-cohort-desc"
                type="text"
                className="input-field"
                value={cohortDesc}
                onChange={(e) => setCohortDesc(e.target.value)}
                maxLength={500}
              />
            </div>
            <div style={{ display: 'flex', gap: '0.5rem' }}>
              <button type="submit" className="btn-primary" disabled={cohortBusy}>
                {cohortBusy
                  ? lang === 'es'
                    ? 'Creando...'
                    : 'Creating...'
                  : lang === 'es'
                    ? 'Crear cohorte'
                    : 'Create Cohort'}
              </button>
              <button
                type="button"
                className="btn-secondary"
                onClick={() => setShowCreateCohort(false)}
              >
                {lang === 'es' ? 'Cancelar' : 'Cancel'}
              </button>
            </div>
          </form>
        </section>
      )}

      {cohortFeedback && (
        <div
          role={cohortFeedback.ok ? 'status' : 'alert'}
          className="callout-box"
          style={{
            margin: 0,
            borderColor: cohortFeedback.ok ? 'var(--emerald)' : 'var(--rose)',
            color: cohortFeedback.ok ? 'var(--emerald)' : 'var(--rose)',
          }}
        >
          {cohortFeedback.msg}
        </div>
      )}

      {errorMsg && (
        <div
          role="alert"
          className="callout-box"
          style={{ margin: 0, borderColor: 'var(--rose)', color: 'var(--rose)' }}
        >
          {errorMsg}
        </div>
      )}

      {data && (
        <>
          <div className="stats-ribbon" style={{ marginBottom: 0 }}>
            <div className="stat-card">
              <span className="stat-label">
                <Users size={14} color="var(--accent)" />
                {lang === 'es' ? 'Perfiles en vista' : 'Visible Profiles'}
              </span>
              <span className="stat-value">{data.summary.total_learners}</span>
              <span className="mini-tag" style={{ width: 'fit-content' }}>auth={data.auth_mode}</span>
            </div>

            <div className="stat-card">
              <span className="stat-label">
                {lang === 'es' ? 'Avance promedio' : 'Avg Completion'}
              </span>
              <span className="stat-value">{data.summary.avg_completion_percent}%</span>
            </div>

            <div className="stat-card">
              <span className="stat-label">
                <Award size={14} color="var(--emerald)" />
                {lang === 'es' ? 'Retos aprobados totales' : 'Total Challenges Passed'}
              </span>
              <span className="stat-value">{data.summary.total_challenges_passed}</span>
            </div>

            <div className="stat-card">
              <span className="stat-label">
                {lang === 'es' ? 'Nota media en Quizzes' : 'Avg Quiz Score'}
              </span>
              <span className="stat-value">{data.summary.avg_quiz_score}%</span>
            </div>
          </div>

          <div className="table-wrapper">
            <table
              className="hw-table"
              style={
                {
                  '--label-2': `'${lang === 'es' ? 'Usuario' : 'Username'}'`,
                  '--label-3': `'${lang === 'es' ? 'Cohorte' : 'Cohort'}'`,
                  '--label-4': `'${lang === 'es' ? 'Rol' : 'Role'}'`,
                  '--label-5': `'${lang === 'es' ? 'Lecciones' : 'Lessons'}'`,
                  '--label-6': `'${lang === 'es' ? 'Media Quiz' : 'Quiz Avg'}'`,
                  '--label-7': `'${lang === 'es' ? 'Ejercicios' : 'Exercises'}'`,
                  '--label-8': `'Capstones'`,
                  '--label-9': `'${lang === 'es' ? 'Pedagogía' : 'Pedagogy'}'`,
                  '--label-10': `'${lang === 'es' ? 'Acciones' : 'Actions'}'`,
                } as React.CSSProperties
              }
            >
              <caption>
                {lang === 'es'
                  ? 'Progreso individual y diagnóstico pedagógico por estudiante / instructor'
                  : 'Per-learner mastery, lab missions, Parsons, and misconception diagnostics'}
              </caption>
              <thead>
                <tr>
                  <th scope="col">{lang === 'es' ? 'Estudiante' : 'Learner'}</th>
                  <th scope="col">{lang === 'es' ? 'Usuario' : 'Username'}</th>
                  <th scope="col">{lang === 'es' ? 'Cohorte' : 'Cohort'}</th>
                  <th scope="col">{lang === 'es' ? 'Rol' : 'Role'}</th>
                  <th scope="col">{lang === 'es' ? 'Lecciones' : 'Lessons'}</th>
                  <th scope="col">{lang === 'es' ? 'Media Quiz' : 'Quiz Avg'}</th>
                  <th scope="col">{lang === 'es' ? 'Ejercicios' : 'Exercises'}</th>
                  <th scope="col">Capstones</th>
                  <th scope="col">{lang === 'es' ? 'Labs / Parsons' : 'Labs / Parsons'}</th>
                  <th scope="col">{lang === 'es' ? 'Detalle' : 'Inspect'}</th>
                </tr>
              </thead>
              <tbody>
                {data.learners.map((row) => (
                  <tr key={row.user_id}>
                    <th scope="row">{row.display_name}</th>
                    <td style={{ fontFamily: 'var(--font-mono)' }}>{row.username}</td>
                    <td>{row.cohort_name || '-'}</td>
                    <td>
                      <span className="badge-chip">{row.role}</span>
                    </td>
                    <td style={{ fontFamily: 'var(--font-mono)' }}>
                      {row.lessons_completed}/{row.lessons_total} ({row.completion_percent}%)
                    </td>
                    <td style={{ fontFamily: 'var(--font-mono)' }}>
                      {row.quiz_attempted_lessons === 0 ? '-' : `${row.avg_quiz_score}%`}
                    </td>
                    <td style={{ fontFamily: 'var(--font-mono)' }}>
                      {row.exercises_passed}/{row.exercises_total}
                    </td>
                    <td style={{ fontFamily: 'var(--font-mono)' }}>
                      {row.capstones_passed}/{row.capstones_total}
                    </td>
                    <td style={{ fontFamily: 'var(--font-mono)' }}>
                      <span>
                        {row.missions_completed ?? 0}M · {row.parsons_completed ?? 0}P
                      </span>
                      {(row.active_misconceptions ?? 0) > 0 && (
                        <span
                          className="mini-tag"
                          style={{
                            marginLeft: '0.4rem',
                            borderColor: 'var(--rose)',
                            color: 'var(--rose)',
                          }}
                        >
                          {row.active_misconceptions} !
                        </span>
                      )}
                    </td>
                    <td>
                      <button
                        type="button"
                        className="btn-secondary"
                        style={{ padding: '0.3rem 0.6rem', fontSize: '0.8rem' }}
                        onClick={() => void openLearnerDetail(row.user_id)}
                      >
                        <UserCog size={13} />
                        {lang === 'es' ? 'Inspeccionar' : 'Inspect'}
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          <section className="card-panel">
            <h3 style={{ marginBottom: '0.85rem', fontSize: '1.05rem' }}>
              {lang === 'es' ? 'Avance promedio de la cohorte por Track' : 'Average Cohort Completion by Track'}
            </h3>
            <div style={{ display: 'grid', gap: '0.65rem' }}>
              {data.tracks.map((tr) => (
                <div key={tr.track_id} style={{ display: 'grid', gap: '0.25rem' }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.86rem' }}>
                    <strong>{pick(tr.title)}</strong>
                    <span style={{ fontFamily: 'var(--font-mono)' }}>
                      {tr.avg_completion_percent}% ({tr.lessons_total} {t('lessonsCount')})
                    </span>
                  </div>
                  <div className="progress-bar-bg">
                    <div
                      className="progress-bar-fill"
                      style={{ width: `${Math.min(100, tr.avg_completion_percent)}%` }}
                    />
                  </div>
                </div>
              ))}
            </div>
          </section>
        </>
      )}

      <dialog
        ref={detailDialogRef}
        className="app-dialog app-dialog-wide"
        aria-labelledby="learner-detail-title"
        onClose={handleDetailDialogClose}
      >
        <div className="dialog-header">
          <div>
            <h2 id="learner-detail-title" style={{ margin: 0, fontSize: '1.15rem' }}>
              {detailData
                ? `${detailData.learner.display_name} (@${detailData.learner.username})`
                : lang === 'es'
                  ? 'Detalle de estudiante'
                  : 'Learner Drill-Down'}
            </h2>
            {detailData && (
              <div style={{ display: 'flex', gap: '0.4rem', flexWrap: 'wrap', marginTop: '0.3rem' }}>
                <span className="badge-chip">{detailData.learner.role}</span>
                {detailData.learner.cohort_name && (
                  <span className="mini-tag">{detailData.learner.cohort_name}</span>
                )}
                {parsedDetailPedagogy?.onboarding?.profileId && (
                  <span className="mini-tag">
                    {lang === 'es' ? 'Perfil' : 'Profile'}: {parsedDetailPedagogy.onboarding.profileId}
                  </span>
                )}
              </div>
            )}
          </div>
          <button
            type="button"
            className="icon-btn"
            aria-label={t('closeBtn')}
            onClick={() => detailDialogRef.current?.close('close')}
          >
            <X size={16} />
          </button>
        </div>

        <div className="dialog-body">
          {detailLoading && !detailData && (
            <p style={{ color: 'var(--text-muted)', margin: 0 }}>
              {lang === 'es' ? 'Cargando detalle del estudiante...' : 'Loading learner profile...'}
            </p>
          )}
          {detailError && (
            <div role="alert" className="callout-box" style={{ borderColor: 'var(--rose)', color: 'var(--rose)' }}>
              {detailError}
            </div>
          )}

          {detailData && detailLearnerId && (
            <>
              <div className="stats-ribbon" style={{ marginBottom: 0 }}>
                <div className="stat-card">
                  <span className="stat-label">{lang === 'es' ? 'Lecciones' : 'Lessons'}</span>
                  <span className="stat-value">{detailData.summary.overall.percent}%</span>
                </div>
                <div className="stat-card">
                  <span className="stat-label">{lang === 'es' ? 'Nota Quiz' : 'Quiz Avg'}</span>
                  <span className="stat-value">
                    {detailData.summary.overall.avg_quiz_score ?? 0}%
                  </span>
                </div>
                <div className="stat-card">
                  <span className="stat-label">{lang === 'es' ? 'Misiones Lab' : 'Lab Missions'}</span>
                  <span className="stat-value">{missionsCompletedCount}</span>
                </div>
                <div className="stat-card">
                  <span className="stat-label">Parsons</span>
                  <span className="stat-value">{parsonsCompletedCount}</span>
                </div>
              </div>

              <section>
                <h3 style={{ fontSize: '0.95rem', marginBottom: '0.45rem' }}>
                  {lang === 'es' ? 'Conceptos erróneos detectados' : 'Detected Misconceptions'}
                </h3>
                {misconceptionsList.length === 0 ? (
                  <p style={{ margin: 0, color: 'var(--text-muted)', fontSize: '0.86rem' }}>
                    {lang === 'es' ? 'Sin alertas activas registradas.' : 'No misconception alerts recorded.'}
                  </p>
                ) : (
                  <div style={{ display: 'grid', gap: '0.45rem' }}>
                    {misconceptionsList.map((mc) => {
                      const info = MISCONCEPTION_CATALOG[mc.tag];
                      return (
                        <div
                          key={mc.tag}
                          className="callout-box"
                          style={{
                            margin: 0,
                            borderColor: mc.resolved ? 'var(--emerald)' : 'var(--rose)',
                            fontSize: '0.84rem',
                          }}
                        >
                          <div style={{ display: 'flex', justifyContent: 'space-between', gap: '0.5rem' }}>
                            <strong style={{ display: 'flex', alignItems: 'center', gap: '0.35rem' }}>
                              {mc.resolved ? (
                                <CheckCircle2 size={14} color="var(--emerald)" />
                              ) : (
                                <AlertTriangle size={14} color="var(--rose)" />
                              )}
                              {info ? pick(info.title) : mc.tag}
                            </strong>
                            <span style={{ fontFamily: 'var(--font-mono)' }}>
                              ×{mc.count} · {mc.resolved ? (lang === 'es' ? 'Resuelto' : 'Resolved') : (lang === 'es' ? 'Activo' : 'Active')}
                            </span>
                          </div>
                        </div>
                      );
                    })}
                  </div>
                )}
              </section>

              <section>
                <h3 style={{ fontSize: '0.95rem', marginBottom: '0.45rem' }}>
                  {lang === 'es' ? 'Retos de programación' : 'Coding Challenges'} ({detailData.challenge_submissions.length})
                </h3>
                {detailData.challenge_submissions.length === 0 ? (
                  <p style={{ margin: 0, color: 'var(--text-muted)', fontSize: '0.86rem' }}>
                    {lang === 'es' ? 'Aún no ha enviado soluciones.' : 'No challenge submissions yet.'}
                  </p>
                ) : (
                  <div style={{ display: 'grid', gap: '0.35rem' }}>
                    {detailData.challenge_submissions.map((sub) => (
                      <div
                        key={sub.challenge_id}
                        style={{
                          display: 'flex',
                          justifyContent: 'space-between',
                          alignItems: 'center',
                          padding: '0.45rem 0.65rem',
                          borderRadius: 'var(--radius-sm)',
                          border: '1px solid var(--border)',
                          fontSize: '0.84rem',
                        }}
                      >
                        <code style={{ fontFamily: 'var(--font-mono)' }}>{sub.challenge_id}</code>
                        <span style={{ fontFamily: 'var(--font-mono)' }}>
                          {sub.passed_tests}/{sub.total_tests} · {sub.attempts}{' '}
                          {lang === 'es' ? 'intentos' : 'attempts'} ·{' '}
                          <strong style={{ color: sub.passed ? 'var(--emerald)' : 'var(--rose)' }}>
                            {sub.passed ? 'PASS' : 'FAIL'}
                          </strong>
                        </span>
                      </div>
                    ))}
                  </div>
                )}
              </section>

              {detailData.learner.user_id !== 'local-default' && (
                <section>
                  <h3 style={{ fontSize: '0.95rem', marginBottom: '0.45rem' }}>
                    {lang === 'es' ? 'Gestión del perfil' : 'Manage Profile'}
                  </h3>
                  <form onSubmit={handleManageLearner} style={{ display: 'grid', gap: '0.65rem' }}>
                    <div style={{ display: 'flex', gap: '0.75rem', flexWrap: 'wrap' }}>
                      <div style={{ display: 'flex', flexDirection: 'column', gap: '0.25rem', flex: 1, minWidth: '180px' }}>
                        <label htmlFor="manage-learner-cohort" style={{ fontWeight: 600, fontSize: '0.84rem' }}>
                          {lang === 'es' ? 'Cohorte asignada' : 'Assigned Cohort'}
                        </label>
                        <select
                          id="manage-learner-cohort"
                          className="input-field"
                          style={{ minWidth: 'unset' }}
                          value={manageCohortId}
                          onChange={(e) => setManageCohortId(e.target.value)}
                        >
                          <option value="">
                            {lang === 'es' ? 'Sin cohorte' : 'Unassigned'}
                          </option>
                          {(data?.cohorts ?? []).map((c) => (
                            <option key={c.id} value={c.id}>
                              {c.name} ({c.code})
                            </option>
                          ))}
                        </select>
                      </div>

                      <div style={{ display: 'flex', flexDirection: 'column', gap: '0.25rem', flex: 1, minWidth: '150px' }}>
                        <label htmlFor="manage-learner-role" style={{ fontWeight: 600, fontSize: '0.84rem' }}>
                          {lang === 'es' ? 'Rol' : 'Role'}
                        </label>
                        <select
                          id="manage-learner-role"
                          className="input-field"
                          style={{ minWidth: 'unset' }}
                          value={manageRole}
                          onChange={(e) =>
                            setManageRole(e.target.value === 'instructor' ? 'instructor' : 'learner')
                          }
                        >
                          <option value="learner">{t('authRoleLearner')}</option>
                          <option value="instructor">{t('authRoleInstructor')}</option>
                        </select>
                      </div>
                    </div>

                    <div style={{ display: 'flex', flexDirection: 'column', gap: '0.25rem' }}>
                      <label htmlFor="manage-reset-pw" style={{ fontWeight: 600, fontSize: '0.84rem' }}>
                        {lang === 'es' ? 'Restablecer contraseña (opcional)' : 'Reset Password (optional)'}
                      </label>
                      <p id="manage-reset-pw-hint" className="field-hint">
                        {lang === 'es'
                          ? 'Mínimo 4 caracteres. Dejar vacío para conservar la contraseña actual.'
                          : 'At least 4 characters. Leave blank to keep the existing password.'}
                      </p>
                      <input
                        id="manage-reset-pw"
                        type="password"
                        className="input-field"
                        value={resetPassword}
                        onChange={(e) => setResetPassword(e.target.value)}
                        minLength={4}
                        maxLength={128}
                        autoComplete="new-password"
                        aria-describedby="manage-reset-pw-hint"
                      />
                    </div>

                    <div>
                      <button type="submit" className="btn-primary" disabled={manageBusy}>
                        {manageBusy
                          ? lang === 'es'
                            ? 'Guardando...'
                            : 'Saving...'
                          : lang === 'es'
                            ? 'Guardar cambios'
                            : 'Save Changes'}
                      </button>
                    </div>

                    {manageFeedback && (
                      <p
                        role={manageFeedback.ok ? 'status' : 'alert'}
                        style={{
                          margin: 0,
                          fontSize: '0.82rem',
                          color: manageFeedback.ok ? 'var(--emerald)' : 'var(--rose)',
                        }}
                      >
                        {manageFeedback.msg}
                      </p>
                    )}
                  </form>
                </section>
              )}
            </>
          )}
        </div>

        <div className="dialog-footer">
          <form method="dialog">
            <button type="submit" value="close" className="btn-secondary">
              {t('closeBtn')}
            </button>
          </form>
        </div>
      </dialog>
    </div>
  );
};
