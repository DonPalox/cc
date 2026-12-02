import React from 'react';
import { AlertTriangle, ArrowRight, Compass, FileCheck2, Puzzle, Radio, Sparkles } from 'lucide-react';
import { useLanguage } from '../../i18n/LanguageContext';
import type {
  LessonSummary,
  ProgressSummary,
  RadarAlertsResponse,
  TrackSummary,
} from '../../types';
import type { PedagogyState } from '../../utils/pedagogyStore';
import type { PracticeTab } from '../Practice/PracticeView';
import { buildDailyStudyQueue, type DailyStudyItem } from './buildDailyStudyQueue';

interface DailyStudyQueueProps {
  tracks: TrackSummary[];
  progress: ProgressSummary | null;
  pedagogy: PedagogyState;
  alerts?: RadarAlertsResponse | null;
  recommendedLesson: { track: TrackSummary; lesson: LessonSummary } | null;
  onSelectLesson: (lessonId: string) => void;
  onOpenPractice: (tab: PracticeTab) => void;
  onOpenRadar?: () => void;
}

export const DailyStudyQueue: React.FC<DailyStudyQueueProps> = ({
  tracks,
  progress,
  pedagogy,
  alerts = null,
  recommendedLesson,
  onSelectLesson,
  onOpenPractice,
  onOpenRadar,
}) => {
  const { pick, t } = useLanguage();
  const queue = buildDailyStudyQueue({
    tracks,
    progress,
    pedagogy,
    alerts,
    recommendedLesson,
  });

  if (queue.length === 0) return null;

  const renderIcon = (kind: DailyStudyItem['kind']) => {
    switch (kind) {
      case 'misconception':
        return <AlertTriangle size={15} color="var(--rose)" aria-hidden="true" />;
      case 'lesson':
        return <Compass size={15} color="var(--accent)" aria-hidden="true" />;
      case 'parsons':
        return <Puzzle size={15} color="var(--emerald)" aria-hidden="true" />;
      case 'exam':
      case 'grader':
        return <FileCheck2 size={15} color="var(--amber)" aria-hidden="true" />;
      case 'radar':
        return <Radio size={15} color="var(--amber)" aria-hidden="true" />;
    }
  };

  const handleAction = (item: DailyStudyItem) => {
    if (item.lessonId) {
      onSelectLesson(item.lessonId);
    } else if (item.practiceTab) {
      onOpenPractice(item.practiceTab);
    } else if (item.kind === 'radar' && onOpenRadar) {
      onOpenRadar();
    }
  };

  return (
    <section
      className="card-panel"
      aria-labelledby="daily-queue-heading"
      style={{ marginBottom: '1.25rem' }}
    >
      <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.35rem' }}>
        <Sparkles size={17} color="var(--accent)" aria-hidden="true" />
        <h2 id="daily-queue-heading" style={{ fontSize: '1.08rem', margin: 0 }}>
          {t('dailyQueueTitle')}
        </h2>
      </div>
      <p style={{ margin: '0 0 0.85rem', color: 'var(--text-muted)', fontSize: '0.86rem' }}>
        {t('dailyQueueSubtitle')}
      </p>

      <div className="daily-queue-grid">
        {queue.map((item) => (
          <article key={item.id} className="daily-queue-card">
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.4rem', flexWrap: 'wrap' }}>
              {renderIcon(item.kind)}
              <span className="badge-chip">{pick(item.badge)}</span>
            </div>
            <strong style={{ fontSize: '0.94rem', lineHeight: 1.35 }}>{pick(item.title)}</strong>
            <span style={{ fontSize: '0.8rem', color: 'var(--text-muted)', lineHeight: 1.4, flex: 1 }}>
              {pick(item.subtitle)}
            </span>
            <button
              type="button"
              className="btn-secondary"
              style={{ alignSelf: 'flex-start', padding: '0.4rem 0.75rem', fontSize: '0.82rem' }}
              onClick={() => handleAction(item)}
            >
              {pick(item.ctaLabel)}
              <ArrowRight size={14} aria-hidden="true" />
            </button>
          </article>
        ))}
      </div>
    </section>
  );
};
