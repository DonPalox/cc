import React, { Suspense, useEffect, useState } from 'react';
import { Award, CheckCircle2, Code2 } from 'lucide-react';
import { api } from '../../api/client';
import { PARSONS_ACTIVITIES } from '../../data/parsonsActivities';
import { useLanguage } from '../../i18n/LanguageContext';
import type { CodingChallenge, TrackSummary } from '../../types';

const GraderWorkspace = React.lazy(() =>
  import('./GraderWorkspace').then((m) => ({ default: m.GraderWorkspace })),
);
const ParsonsWorkspace = React.lazy(() =>
  import('./ParsonsWorkspace').then((m) => ({ default: m.ParsonsWorkspace })),
);
const TrackExamWorkspace = React.lazy(() =>
  import('./TrackExamWorkspace').then((m) => ({ default: m.TrackExamWorkspace })),
);

export type PracticeTab = 'grader' | 'parsons' | 'capstones' | 'exams';

interface PracticeViewProps {
  tracks: TrackSummary[];
  initialTab?: PracticeTab;
  initialChallengeId?: string | null;
  onPracticeUpdated: () => void;
  onLocationChange?: (tab: PracticeTab, challengeId: string | null) => void;
  userId?: number | string;
}

export const PracticeView: React.FC<PracticeViewProps> = ({
  tracks,
  initialTab = 'grader',
  initialChallengeId = null,
  onPracticeUpdated,
  onLocationChange,
  userId,
}) => {
  const { lang, pick, t } = useLanguage();
  const [activeTab, setActiveTab] = useState<PracticeTab>(initialTab);
  const [challenges, setChallenges] = useState<CodingChallenge[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [trackFilter, setTrackFilter] = useState<string>('all');
  const [statusFilter, setStatusFilter] = useState<'all' | 'pending' | 'passed'>('all');
  const [selectedExId, setSelectedExId] = useState<string>('ex-phase0-visual-interference');
  const [selectedCapId, setSelectedCapId] = useState<string>('cap-algorithms');
  const [selectedExamTrackId, setSelectedExamTrackId] = useState<string | null>(null);

  const refreshChallenges = async () => {
    setLoading(true);
    setLoadError(null);
    try {
      const res = await api.getChallenges();
      setChallenges(res.challenges);
    } catch (err) {
      setLoadError(err instanceof Error ? err.message : String(err));
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    setActiveTab(initialTab);
  }, [initialTab]);

  useEffect(() => {
    const controller = new AbortController();
    setLoading(true);
    setLoadError(null);
    api
      .getChallenges(undefined, controller.signal)
      .then((res) => {
        if (!controller.signal.aborted) {
          setChallenges(res.challenges);
          setLoading(false);
        }
      })
      .catch((err) => {
        if (controller.signal.aborted || (err as { name?: string })?.name === 'AbortError') return;
        setChallenges([]);
        setLoadError(err instanceof Error ? err.message : String(err));
        setLoading(false);
      });
    return () => {
      controller.abort();
    };
  }, []);

  useEffect(() => {
    if (!initialChallengeId) return;
    if (initialTab === 'exams') {
      setSelectedExamTrackId(initialChallengeId);
      setActiveTab('exams');
      return;
    }
    if (challenges.length === 0) return;
    const target = challenges.find((c) => c.id === initialChallengeId);
    if (target) {
      if (target.kind === 'capstone') {
        setSelectedCapId(target.id);
        setActiveTab('capstones');
      } else {
        setSelectedExId(target.id);
        setActiveTab('grader');
      }
    }
  }, [initialChallengeId, initialTab, challenges]);

  const exercises = challenges.filter((c) => c.kind === 'exercise');
  const capstones = challenges.filter((c) => c.kind === 'capstone');

  const matchesFilters = (c: CodingChallenge) => {
    if (trackFilter !== 'all' && c.track_id !== trackFilter) return false;
    const passed = Boolean(c.submission?.passed);
    if (statusFilter === 'pending' && passed) return false;
    if (statusFilter === 'passed' && !passed) return false;
    return true;
  };

  const filteredExercises = exercises.filter(matchesFilters);
  const filteredCapstones = capstones.filter(matchesFilters);

  const activeExercise =
    filteredExercises.find((e) => e.id === selectedExId) || filteredExercises[0] || null;
  const activeCapstone =
    filteredCapstones.find((c) => c.id === selectedCapId) || filteredCapstones[0] || null;

  const tabs: { id: PracticeTab; label: string }[] = [
    { id: 'grader', label: `${t('tabGrader')} (${exercises.length})` },
    { id: 'parsons', label: `${t('tabParsons')} (${PARSONS_ACTIVITIES.length})` },
    { id: 'capstones', label: `${t('tabCapstones')} (${capstones.length})` },
    { id: 'exams', label: `${t('tabExams')} (${tracks.length})` },
  ];

  const renderFilterToolbar = (shownCount: number, totalCount: number) => (
    <div
      style={{
        display: 'flex',
        justifyContent: 'space-between',
        alignItems: 'center',
        flexWrap: 'wrap',
        gap: '0.6rem',
        marginBottom: '0.9rem',
        paddingBottom: '0.75rem',
        borderBottom: '1px solid var(--border)',
      }}
    >
      <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', flexWrap: 'wrap' }}>
        <select
          aria-label={t('filterByTrackLabel')}
          value={trackFilter}
          onChange={(e) => setTrackFilter(e.target.value)}
          style={{
            padding: '0.4rem 0.65rem',
            borderRadius: 'var(--radius-sm)',
            border: '1px solid var(--border-strong)',
            background: 'var(--surface-alt)',
            color: 'inherit',
            fontSize: '0.84rem',
          }}
        >
          <option value="all">{t('filterAllTracks')}</option>
          {tracks.map((tr) => (
            <option key={tr.id} value={tr.id}>
              {pick(tr.title)}
            </option>
          ))}
        </select>

        {(['all', 'pending', 'passed'] as const).map((st) => (
          <button
            key={st}
            type="button"
            className={statusFilter === st ? 'btn-primary' : 'btn-secondary'}
            style={{ fontSize: '0.8rem', padding: '0.36rem 0.65rem' }}
            onClick={() => setStatusFilter(st)}
          >
            {st === 'all'
              ? t('filterAllStatus')
              : st === 'pending'
                ? t('filterPending')
                : t('filterPassed')}
          </button>
        ))}
      </div>
      <span className="mini-tag">
        {shownCount} / {totalCount}
      </span>
    </div>
  );

  const handleTabKeyDown = (e: React.KeyboardEvent, idx: number) => {
    let next: number;
    if (e.key === 'ArrowRight') next = (idx + 1) % tabs.length;
    else if (e.key === 'ArrowLeft') next = (idx - 1 + tabs.length) % tabs.length;
    else if (e.key === 'Home') next = 0;
    else if (e.key === 'End') next = tabs.length - 1;
    else return;
    e.preventDefault();
    const nextTab = tabs[next].id;
    setActiveTab(nextTab);
    onLocationChange?.(
      nextTab,
      nextTab === 'grader'
        ? selectedExId
        : nextTab === 'capstones'
          ? selectedCapId
          : nextTab === 'exams'
            ? selectedExamTrackId
            : null,
    );
    document.getElementById(`practice-tab-${nextTab}`)?.focus();
  };

  const handleSaved = () => {
    refreshChallenges();
    onPracticeUpdated();
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
      <header className="card-panel">
        <h2 style={{ marginBottom: '0.35rem' }}>{t('practiceTitle')}</h2>
        <p style={{ margin: 0, color: 'var(--text-muted)' }}>{t('practiceSubtitle')}</p>
      </header>

      <div className="tabs-container" style={{ marginTop: 0 }}>
        <div role="tablist" aria-label={t('practiceTitle')}>
          {tabs.map((tb, idx) => (
            <button
              key={tb.id}
              id={`practice-tab-${tb.id}`}
              type="button"
              role="tab"
              aria-selected={activeTab === tb.id}
              onClick={() => {
                setActiveTab(tb.id);
                onLocationChange?.(
                  tb.id,
                  tb.id === 'grader'
                    ? selectedExId
                    : tb.id === 'capstones'
                      ? selectedCapId
                      : tb.id === 'exams'
                        ? selectedExamTrackId
                        : null,
                );
              }}
              onKeyDown={(e) => handleTabKeyDown(e, idx)}
            >
              {tb.label}
            </button>
          ))}
        </div>

        <div role="tabpanel" aria-labelledby="practice-tab-grader" hidden={activeTab !== 'grader'}>
          <div className="tab-panel-body">
            {renderFilterToolbar(filteredExercises.length, exercises.length)}
            <div style={{ display: 'flex', gap: '0.45rem', flexWrap: 'wrap', marginBottom: '1rem' }}>
              {filteredExercises.map((ex) => {
                const selected = activeExercise?.id === ex.id;
                const passed = Boolean(ex.submission?.passed);
                return (
                  <button
                    key={ex.id}
                    type="button"
                    className={selected ? 'btn-primary' : 'btn-secondary'}
                    style={{ fontSize: '0.82rem', padding: '0.45rem 0.75rem' }}
                    onClick={() => {
                      setSelectedExId(ex.id);
                      onLocationChange?.('grader', ex.id);
                    }}
                  >
                    {passed ? <CheckCircle2 size={14} /> : <Code2 size={14} />}
                    {pick(ex.title)}
                  </button>
                );
              })}
            </div>

            {activeExercise ? (
              <Suspense
                fallback={
                  <p style={{ color: 'var(--text-muted)' }}>{t('loadingWorkspace')}</p>
                }
              >
                <GraderWorkspace
                  challenge={activeExercise}
                  onSubmissionSaved={handleSaved}
                  userId={userId}
                />
              </Suspense>
            ) : loading ? (
              <p style={{ color: 'var(--text-muted)' }}>
                {lang === 'es' ? 'Cargando ejercicios...' : 'Loading exercises...'}
              </p>
            ) : loadError ? (
              <div className="callout-box" role="alert" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: '0.75rem', flexWrap: 'wrap' }}>
                <span style={{ color: 'var(--rose)' }}>{loadError}</span>
                <button type="button" className="btn-secondary" onClick={() => void refreshChallenges()}>
                  {lang === 'es' ? 'Reintentar' : 'Retry'}
                </button>
              </div>
            ) : (
              <div className="callout-box" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: '0.75rem', flexWrap: 'wrap' }}>
                <span>
                  {lang === 'es'
                    ? 'Ningún ejercicio coincide con los filtros actuales.'
                    : 'No exercises match the active filters.'}
                </span>
                <button
                  type="button"
                  className="btn-secondary"
                  onClick={() => {
                    setTrackFilter('all');
                    setStatusFilter('all');
                  }}
                >
                  {t('filterAllStatus')}
                </button>
              </div>
            )}
          </div>
        </div>

        <div role="tabpanel" aria-labelledby="practice-tab-parsons" hidden={activeTab !== 'parsons'}>
          <div className="tab-panel-body">
            <Suspense fallback={<p style={{ color: 'var(--text-muted)' }}>{t('loadingWorkspace')}</p>}>
              <ParsonsWorkspace userId={userId} />
            </Suspense>
          </div>
        </div>

        <div role="tabpanel" aria-labelledby="practice-tab-capstones" hidden={activeTab !== 'capstones'}>
          <div className="tab-panel-body">
            {renderFilterToolbar(filteredCapstones.length, capstones.length)}
            <div
              style={{
                display: 'grid',
                gridTemplateColumns: 'repeat(auto-fill, minmax(250px, 1fr))',
                gap: '0.75rem',
                marginBottom: '1.15rem',
              }}
            >
              {filteredCapstones.map((cap) => {
                const selected = activeCapstone?.id === cap.id;
                const passed = Boolean(cap.submission?.passed);
                return (
                  <button
                    key={cap.id}
                    type="button"
                    className="lesson-link-btn"
                    style={{
                      flexDirection: 'column',
                      alignItems: 'flex-start',
                      borderColor: selected ? 'var(--accent)' : undefined,
                      background: selected ? 'var(--accent-soft)' : undefined,
                    }}
                    onClick={() => {
                      setSelectedCapId(cap.id);
                      onLocationChange?.('capstones', cap.id);
                    }}
                  >
                    <div style={{ display: 'flex', justifyContent: 'space-between', width: '100%' }}>
                      <span className="badge-chip">{cap.track_id}</span>
                      {passed ? <CheckCircle2 size={16} color="var(--emerald)" /> : <Award size={16} color="var(--text-muted)" />}
                    </div>
                    <strong style={{ fontSize: '0.88rem' }}>{pick(cap.title)}</strong>
                    <span className="lesson-meta">
                      {cap.milestones.length} milestones · {cap.estimated_minutes} {t('minRead')}
                    </span>
                  </button>
                );
              })}
            </div>

            {activeCapstone ? (
              <Suspense
                fallback={
                  <p style={{ color: 'var(--text-muted)' }}>{t('loadingWorkspace')}</p>
                }
              >
                <GraderWorkspace
                  challenge={activeCapstone}
                  onSubmissionSaved={handleSaved}
                  userId={userId}
                />
              </Suspense>
            ) : loading ? (
              <p style={{ color: 'var(--text-muted)' }}>
                {lang === 'es' ? 'Cargando proyectos Capstone...' : 'Loading Capstone projects...'}
              </p>
            ) : loadError ? (
              <div className="callout-box" role="alert" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: '0.75rem', flexWrap: 'wrap' }}>
                <span style={{ color: 'var(--rose)' }}>{loadError}</span>
                <button type="button" className="btn-secondary" onClick={() => void refreshChallenges()}>
                  {lang === 'es' ? 'Reintentar' : 'Retry'}
                </button>
              </div>
            ) : capstones.length > 0 && (
              <div className="callout-box" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: '0.75rem', flexWrap: 'wrap' }}>
                <span>
                  {lang === 'es'
                    ? 'Ningún proyecto Capstone coincide con los filtros actuales.'
                    : 'No Capstone projects match the active filters.'}
                </span>
                <button
                  type="button"
                  className="btn-secondary"
                  onClick={() => {
                    setTrackFilter('all');
                    setStatusFilter('all');
                  }}
                >
                  {t('filterAllStatus')}
                </button>
              </div>
            )}
          </div>
        </div>

        <div role="tabpanel" aria-labelledby="practice-tab-exams" hidden={activeTab !== 'exams'}>
          <div className="tab-panel-body">
            <Suspense fallback={<p style={{ color: 'var(--text-muted)' }}>{t('loadingWorkspace')}</p>}>
              <TrackExamWorkspace
                initialTrackId={selectedExamTrackId}
                userId={userId}
                onExamCompleted={onPracticeUpdated}
                onSelectTrack={(trackId) => {
                  setSelectedExamTrackId(trackId);
                  onLocationChange?.('exams', trackId);
                }}
              />
            </Suspense>
          </div>
        </div>
      </div>
    </div>
  );
};
