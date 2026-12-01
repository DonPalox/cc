import { pilotKey, pilotLesson, reviewDue } from '../Lesson/interferenceSchedule';
import React, { Suspense, useMemo, useState } from 'react';
import {
  Award,
  CheckCircle2,
  Circle,
  Code2,
  Compass,
  FlaskConical,
  GitBranch,
  Puzzle,
  Radio,
} from 'lucide-react';
import { PARSONS_ACTIVITIES } from '../../data/parsonsActivities';
import { useLanguage } from '../../i18n/LanguageContext';
import type {
  AuthUser,
  ProgressRecord,
  ProgressSummary,
  RadarAlertsResponse,
  TrackSummary,
} from '../../types';
import { computeLessonMastery, usePedagogyState } from '../../utils/pedagogyStore';
import type { PracticeTab } from '../Practice/PracticeView';
import { DailyStudyQueue } from './DailyStudyQueue';
import { MisconceptionsPanel } from './MisconceptionsPanel';
import { PrerequisiteGraph } from './PrerequisiteGraph';

const OnboardingDiagnosticModal = React.lazy(() =>
  import('./OnboardingDiagnosticModal').then((m) => ({
    default: m.OnboardingDiagnosticModal,
  })),
);
const PortfolioCertificateDialog = React.lazy(() =>
  import('../Portfolio/PortfolioCertificateDialog').then((m) => ({
    default: m.PortfolioCertificateDialog,
  })),
);

interface RoadmapViewProps {
  tracks: TrackSummary[];
  progress: ProgressSummary | null;
  alerts?: RadarAlertsResponse | null;
  userId?: number | string;
  authUser?: AuthUser | null;
  onSelectLesson: (lessonId: string) => void;
  onOpenSimulator: () => void;
  onOpenPractice: (tab: PracticeTab) => void;
  onOpenRadar?: () => void;
}

export const RoadmapView: React.FC<RoadmapViewProps> = ({
  tracks,
  progress,
  alerts = null,
  userId,
  authUser = null,
  onSelectLesson,
  onOpenSimulator,
  onOpenPractice,
  onOpenRadar,
}) => {
  const { lang, pick, t } = useLanguage();
  const { state: pedagogy, saveOnboarding, recordMisconception } = usePedagogyState(userId);
  const dueForPilotReview = reviewDue(pedagogy.checkpoints);
  const offerPilot = dueForPilotReview || !pedagogy.checkpoints[pilotKey('transfer')]?.correct;
  const [search, setSearch] = useState<string>('');
  const [categoryFilter, setCategoryFilter] = useState<'all' | 'core' | 'specialization'>('all');
  const [showGraph, setShowGraph] = useState<boolean>(true);
  const [diagnosticOpen, setDiagnosticOpen] = useState<boolean>(false);
  const [portfolioOpen, setPortfolioOpen] = useState<boolean>(false);

  const completedMap = useMemo(() => {
    const map = new Map<string, ProgressRecord>();
    for (const p of progress?.lessons || []) {
      map.set(p.lesson_id, p);
    }
    return map;
  }, [progress]);

  const trackProgressMap = useMemo(() => {
    const map = new Map<string, { completed: number; total: number; percent: number }>();
    for (const tp of progress?.tracks || []) {
      map.set(tp.track_id, tp);
    }
    return map;
  }, [progress]);

  // Compute Recommended Next Lesson (first uncompleted lesson whose prerequisites are done)
  const recommendedLesson = useMemo(() => {
    const orderedTracks = [...tracks].sort((a, b) => a.phase_order - b.phase_order);
    let fallback: { track: TrackSummary; lesson: TrackSummary['lessons'][number] } | null = null;
    for (const tr of orderedTracks) {
      for (const ls of tr.lessons) {
        const done = Boolean(completedMap.get(ls.id)?.completed);
        if (done) continue;
        if (!fallback) fallback = { track: tr, lesson: ls };
        const prereqsMet = ls.prerequisites.every((pid) =>
          Boolean(completedMap.get(pid)?.completed),
        );
        if (prereqsMet) {
          return { track: tr, lesson: ls };
        }
      }
    }
    return fallback;
  }, [tracks, completedMap]);

  const handleOpenTrackNext = (track: TrackSummary) => {
    const nextUnfinished = track.lessons.find((ls) => !completedMap.get(ls.id)?.completed);
    onSelectLesson((nextUnfinished || track.lessons[0]).id);
  };

  const filterTrack = (track: TrackSummary) => {
    const q = search.trim().toLowerCase();
    if (!q) return track;
    const trackBlob = `${track.title.es} ${track.title.en} ${track.subtitle.es} ${track.subtitle.en}`.toLowerCase();
    const matchingLessons = track.lessons.filter((l) => {
      const lBlob = `${l.title.es} ${l.title.en} ${l.summary.es} ${l.summary.en} ${l.tags.join(' ')}`.toLowerCase();
      return lBlob.includes(q);
    });
    if (trackBlob.includes(q)) return track;
    if (matchingLessons.length > 0) return { ...track, lessons: matchingLessons };
    return null;
  };

  const filteredTracks = tracks
    .filter((tr) => categoryFilter === 'all' || tr.category === categoryFilter)
    .map(filterTrack)
    .filter((tr): tr is TrackSummary => tr !== null);

  const totalSpecCount = tracks.filter((tr) => tr.category === 'specialization').length;
  const coreTracks = filteredTracks.filter((tr) => tr.category === 'core');
  const specTracks = filteredTracks.filter((tr) => tr.category === 'specialization');

  const parsonsSolvedCount = PARSONS_ACTIVITIES.filter(
    (a) => pedagogy.parsonsProgress[a.id]?.completed,
  ).length;

  const difficultyLabel = (d: string) => {
    if (d === 'beginner') return t('difficultyBeginner');
    if (d === 'intermediate') return t('difficultyIntermediate');
    if (d === 'advanced') return t('difficultyAdvanced');
    return t('difficultyFrontier');
  };

  const renderTrackCard = (track: TrackSummary) => {
    const stats = trackProgressMap.get(track.id) || {
      completed: 0,
      total: track.lessons.length,
      percent: 0,
    };
    const trackAlerts = alerts?.track_alert_counts?.[track.id] || 0;
    const isProfileRecommended = Boolean(
      pedagogy.onboarding?.recommendedTracks?.includes(track.id),
    );

    const phaseNum = track.phase_order < 0 ? '00' : String(track.phase_order);
    const phasePad = track.phase_order < 0 ? '00' : phaseNum.padStart(2, '0');

    return (
      <article
        key={track.id}
        className={`track-card${isProfileRecommended ? ' is-recommended' : ''}`}
      >
        <div
          className="track-index"
          data-phase={phaseNum}
          data-pad={phasePad}
          aria-hidden="true"
        />
        <div className="track-top">
          <div style={{ display: 'flex', gap: '0.4rem', flexWrap: 'wrap', alignItems: 'center' }}>
            <span className="badge-chip">{track.badge}</span>
            {isProfileRecommended && (
              <span className="mastery-badge-l2 badge-chip" style={{ fontSize: '0.72rem' }}>
                {lang === 'es' ? 'Tu ruta' : 'Your path'}
              </span>
            )}
            {trackAlerts > 0 && (
              <span className="mini-tag" style={{ borderColor: 'var(--amber)', color: 'var(--amber)', fontWeight: 700 }}>
                Radar +{trackAlerts}
              </span>
            )}
          </div>
          <span style={{ fontSize: '0.8rem', color: 'var(--text-muted)', fontVariantNumeric: 'tabular-nums' }}>
            {stats.completed}/{stats.total} {t('lessonsCount')} ({stats.percent}%)
          </span>
        </div>

        <div className="track-head">
          <h3 style={{ marginBottom: '0.25rem', fontSize: '1.12rem' }}>{pick(track.title)}</h3>
          <p style={{ margin: 0, fontSize: '0.88rem', color: 'var(--text-muted)' }}>
            {pick(track.subtitle)}
          </p>
        </div>

        <div className="progress-bar-bg" aria-hidden="true">
          <div className="progress-bar-fill" style={{ width: `${stats.percent}%` }} />
        </div>

        <p className="track-desc" style={{ margin: 0, fontSize: '0.86rem', color: 'var(--text-muted)' }}>
          {pick(track.description)}
        </p>

        <div className="lesson-list">
          {track.lessons.map((lesson) => {
            const p = completedMap.get(lesson.id);
            const isDone = Boolean(p?.completed);
            const lessonAlert = alerts?.lesson_alert_counts?.[lesson.id] || 0;
            const mastery = computeLessonMastery(
              lesson.id,
              p,
              progress?.challenge_progress ?? [],
              pedagogy,
            );
            return (
              <button
                key={lesson.id}
                type="button"
                className="lesson-link-btn"
                onClick={() => onSelectLesson(lesson.id)}
              >
                <span style={{ display: 'flex', alignItems: 'center', gap: '0.55rem' }}>
                  {isDone ? (
                    <CheckCircle2 size={16} color="var(--emerald)" aria-hidden="true" />
                  ) : (
                    <Circle size={16} color="var(--text-muted)" aria-hidden="true" />
                  )}
                  <span style={{ fontWeight: 600, fontSize: '0.88rem' }}>
                    {lesson.order}. {pick(lesson.title)}
                  </span>
                </span>
                <span className="lesson-meta" style={{ display: 'inline-flex', alignItems: 'center', gap: '0.35rem' }}>
                  {mastery.level > 0 && (
                    <span
                      className={`badge-chip mastery-badge-l${mastery.level}`}
                      style={{ fontSize: '0.7rem', padding: '0.1rem 0.45rem' }}
                      title={lang === 'es' ? mastery.labelEs : mastery.labelEn}
                    >
                      L{mastery.level}
                    </span>
                  )}
                  <span>
                    {lessonAlert > 0 ? `Radar · ` : ''}
                    {difficultyLabel(lesson.difficulty)} · {lesson.estimated_minutes} {t('minRead')}
                  </span>
                </span>
              </button>
            );
          })}
        </div>
      </article>
    );
  };

  return (
    <div>
      <section className="hero-card">
        <div className="hero-head">
          <h1>{t('heroTitle')}</h1>
        </div>
        <div className="hero-body">
          <p>{t('heroLead')}</p>
          <div className="hero-actions">
            {offerPilot && <button type="button" className="btn-primary" onClick={() => onSelectLesson(pilotLesson)}>
              {dueForPilotReview
                ? (lang === 'es' ? 'Repasar interferencia' : 'Review interference')
                : (lang === 'es' ? 'Probar interferencia · 5 min' : 'Try interference · 5 min')}
            </button>}
            <button
              type="button"
              className={offerPilot ? "btn-secondary" : "btn-primary"}
              onClick={() =>
                onSelectLesson(
                  pedagogy.onboarding?.recommendedLessonId ||
                    recommendedLesson?.lesson.id ||
                    'pre0-complex-argand',
                )
              }
            >
              {t('heroStartBtn')}
            </button>
            <button
              type="button"
              className="btn-secondary"
              onClick={() => setDiagnosticOpen(true)}
            >
              <Compass size={16} aria-hidden="true" />
              {pedagogy.onboarding
                ? lang === 'es'
                  ? `Ruta personalizada (${pedagogy.onboarding.score}/${pedagogy.onboarding.totalQuestions})`
                  : `Personalized path (${pedagogy.onboarding.score}/${pedagogy.onboarding.totalQuestions})`
                : lang === 'es'
                  ? 'Diagnóstico de nivelación (8 preguntas)'
                  : 'Placement diagnostic (8 questions)'}
            </button>
            <button type="button" className="btn-secondary" onClick={onOpenSimulator}>
              <FlaskConical size={16} aria-hidden="true" />
              {t('heroLabsBtn')}
            </button>
            <button
              type="button"
              className="btn-secondary"
              onClick={() => setPortfolioOpen(true)}
            >
              <Award size={16} aria-hidden="true" />
              {t('portfolioOpenBtn')}
            </button>
          </div>
        </div>
      </section>

      {progress?.practice && (
        <section className="stats-ribbon" aria-label="Practice overview">
          <div className="stat-card">
            <span className="stat-label">{t('statsLessons')}</span>
            <strong className="stat-value">
              {progress.overall.completed}/{progress.overall.total}
            </strong>
            <span className="lesson-meta">{progress.overall.percent}%</span>
          </div>
          <button
            type="button"
            className="stat-card stat-btn"
            onClick={() => onOpenPractice('grader')}
          >
            <span className="stat-label">
              <Code2 size={14} aria-hidden="true" /> {t('statsExercises')}
            </span>
            <strong className="stat-value">
              {progress.practice.exercises_passed}/{progress.practice.exercises_total}
            </strong>
            <span className="lesson-meta">{t('tabGrader')}</span>
          </button>
          <button
            type="button"
            className="stat-card stat-btn"
            onClick={() => onOpenPractice('parsons')}
          >
            <span className="stat-label">
              <Puzzle size={14} aria-hidden="true" /> {t('tabParsons')}
            </span>
            <strong className="stat-value">
              {parsonsSolvedCount}/{PARSONS_ACTIVITIES.length}
            </strong>
            <span className="lesson-meta">
              {lang === 'es' ? 'Parsons · Debug · Predict' : 'Parsons · Debug · Predict'}
            </span>
          </button>
          <button
            type="button"
            className="stat-card stat-btn"
            onClick={() => onOpenPractice('capstones')}
          >
            <span className="stat-label">
              <Award size={14} aria-hidden="true" /> {t('statsCapstones')}
            </span>
            <strong className="stat-value">
              {progress.practice.capstones_passed}/{progress.practice.capstones_total}
            </strong>
            <span className="lesson-meta">{t('tabCapstones')}</span>
          </button>
        </section>
      )}

      <DailyStudyQueue
        tracks={tracks}
        progress={progress}
        pedagogy={pedagogy}
        alerts={alerts}
        recommendedLesson={recommendedLesson}
        onSelectLesson={onSelectLesson}
        onOpenPractice={onOpenPractice}
        onOpenRadar={onOpenRadar}
      />

      <MisconceptionsPanel
        misconceptions={pedagogy.misconceptions}
        onSelectLesson={onSelectLesson}
      />

      {/* Recommended Next Lesson + Frontier Alerts */}
      <section className="lab-grid-2" style={{ marginBottom: '1.25rem' }}>
        <div
          className="card-panel"
          style={{
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
            gap: '0.85rem',
            flexWrap: 'wrap',
          }}
        >
          <div style={{ flex: 1, minWidth: '220px' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.45rem', color: 'var(--accent)', fontSize: '0.82rem', fontWeight: 700, marginBottom: '0.25rem' }}>
              <Compass size={15} aria-hidden="true" />
              {t('nextLessonTitle')}
            </div>
            {recommendedLesson ? (
              <>
                <strong style={{ display: 'block', fontSize: '1rem' }}>
                  {pick(recommendedLesson.lesson.title)}
                </strong>
                <span className="lesson-meta">
                  {pick(recommendedLesson.track.title)} · {recommendedLesson.lesson.estimated_minutes} {t('minRead')}
                </span>
              </>
            ) : (
              <strong style={{ color: 'var(--emerald)' }}>{t('nextLessonAllDone')}</strong>
            )}
          </div>
          {recommendedLesson && (
            <button
              type="button"
              className="btn-primary"
              onClick={() => onSelectLesson(recommendedLesson.lesson.id)}
            >
              {t('openLessonBtn')}
            </button>
          )}
        </div>

        {alerts && alerts.highlights.length > 0 && (
          <div
            className="card-panel"
            style={{
              display: 'flex',
              justifyContent: 'space-between',
              alignItems: 'center',
              gap: '0.85rem',
              flexWrap: 'wrap',
            }}
          >
            <div style={{ flex: 1, minWidth: '220px' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '0.45rem', color: 'var(--amber)', fontSize: '0.82rem', fontWeight: 700, marginBottom: '0.25rem' }}>
                <Radio size={15} aria-hidden="true" />
                {t('frontierAlertsBanner')}
              </div>
              <strong style={{ display: 'block', fontSize: '0.94rem' }}>
                {alerts.highlights[0].title}
              </strong>
              <span className="lesson-meta">
                {alerts.highlights[0].source} · {alerts.highlights[0].published_at} · Impact {alerts.highlights[0].impact_score}
              </span>
            </div>
            {onOpenRadar && (
              <button type="button" className="btn-secondary" onClick={onOpenRadar}>
                {t('navRadar')}
              </button>
            )}
          </div>
        )}
      </section>

      {/* Collapsible Prerequisite Dependency Graph */}
      <section className="card-panel" style={{ marginBottom: '1.25rem', padding: '1rem 1.25rem' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.5rem' }}>
          <strong style={{ display: 'flex', alignItems: 'center', gap: '0.45rem', fontSize: '0.96rem' }}>
            <GitBranch size={16} color="var(--accent)" aria-hidden="true" />
            {t('prereqGraphTitle')}
          </strong>
          <button
            type="button"
            className="icon-btn"
            aria-expanded={showGraph}
            onClick={() => setShowGraph((v) => !v)}
          >
            {showGraph ? (lang === 'es' ? 'Ocultar grafo' : 'Hide graph') : (lang === 'es' ? 'Mostrar grafo' : 'Show graph')}
          </button>
        </div>
        {showGraph && tracks.length > 0 && (
          <div style={{ marginTop: '0.75rem' }}>
            <PrerequisiteGraph
              tracks={tracks}
              trackProgressMap={trackProgressMap}
              trackAlertCounts={alerts?.track_alert_counts}
              onSelectTrack={handleOpenTrackNext}
            />
          </div>
        )}
      </section>

      <div className="search-bar">
        <input
          type="search"
          className="input-field"
          style={{ flex: 1, maxWidth: '420px' }}
          placeholder={t('searchPlaceholder')}
          aria-label={t('searchPlaceholder')}
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />
        <div style={{ display: 'flex', gap: '0.4rem', flexWrap: 'wrap' }}>
          {[
            { id: 'all', label: t('allFilter') },
            { id: 'core', label: lang === 'es' ? 'Tronco Común (Pre-0 a 2)' : 'Core (Pre-0 to 2)' },
            {
              id: 'specialization',
              label: `${totalSpecCount} ${lang === 'es' ? 'Especializaciones' : 'Specializations'}`,
            },
          ].map((opt) => (
            <button
              key={opt.id}
              type="button"
              className={categoryFilter === opt.id ? 'btn-primary' : 'btn-secondary'}
              onClick={() => setCategoryFilter(opt.id as typeof categoryFilter)}
            >
              {opt.label}
            </button>
          ))}
        </div>
      </div>

      {coreTracks.length > 0 && (
        <section className="tracks-section">
          <div className="section-header">
            <div>
              <h2>{t('coreSectionTitle')}</h2>
              <p>{t('coreSectionDesc')}</p>
            </div>
          </div>
          <div className="tracks-grid tracks-grid--core">{coreTracks.map(renderTrackCard)}</div>
        </section>
      )}

      {specTracks.length > 0 && (
        <section className="tracks-section">
          <div className="section-header">
            <div>
              <h2>{t('specSectionTitle')}</h2>
              <p>{t('specSectionDesc')}</p>
            </div>
          </div>
          <div className="tracks-grid tracks-grid--spec">{specTracks.map(renderTrackCard)}</div>
        </section>
      )}

      <Suspense fallback={null}>
        {diagnosticOpen && (
          <OnboardingDiagnosticModal
            open={diagnosticOpen}
            onClose={() => setDiagnosticOpen(false)}
            onSaveOnboarding={saveOnboarding}
            onRecordMisconception={recordMisconception}
            onStartLesson={onSelectLesson}
          />
        )}
        {portfolioOpen && (
          <PortfolioCertificateDialog
            open={portfolioOpen}
            onClose={() => setPortfolioOpen(false)}
            tracks={tracks}
            progress={progress}
            pedagogy={pedagogy}
            authUser={authUser}
          />
        )}
      </Suspense>
    </div>
  );
};
