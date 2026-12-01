import React from 'react';
import { AlertTriangle, ArrowRight, Compass, FileCheck2, Puzzle, Radio, Sparkles } from 'lucide-react';
import { PARSONS_ACTIVITIES } from '../../data/parsonsActivities';
import { useLanguage } from '../../i18n/LanguageContext';
import type {
  BiText,
  LessonSummary,
  ProgressSummary,
  RadarAlertsResponse,
  TrackSummary,
} from '../../types';
import { MISCONCEPTION_CATALOG, type PedagogyState } from '../../utils/pedagogyStore';
import type { PracticeTab } from '../Practice/PracticeView';

export interface DailyStudyItem {
  id: string;
  kind: 'misconception' | 'lesson' | 'parsons' | 'exam' | 'grader' | 'radar';
  badge: BiText;
  title: BiText;
  subtitle: BiText;
  ctaLabel: BiText;
  lessonId?: string;
  practiceTab?: PracticeTab;
}

export interface BuildDailyQueueInput {
  tracks: TrackSummary[];
  progress: ProgressSummary | null;
  pedagogy: PedagogyState;
  alerts?: RadarAlertsResponse | null;
  recommendedLesson: { track: TrackSummary; lesson: LessonSummary } | null;
}

export function buildDailyStudyQueue({
  tracks,
  progress,
  pedagogy,
  alerts = null,
  recommendedLesson,
}: BuildDailyQueueInput): DailyStudyItem[] {
  const items: DailyStudyItem[] = [];

  // 1. Highest-priority unresolved misconception for immediate remediation
  const unresolved = Object.values(pedagogy.misconceptions)
    .filter((mc) => !mc.resolved && mc.count > 0)
    .sort((a, b) => {
      if (b.count !== a.count) return b.count - a.count;
      return b.lastSeenAt.localeCompare(a.lastSeenAt);
    });

  if (unresolved.length > 0) {
    const topMc = unresolved[0];
    const info = MISCONCEPTION_CATALOG[topMc.tag];
    const lessonId = info?.lessonId || topMc.lessonId || 'pre0-complex-argand';
    items.push({
      id: `mc:${topMc.tag}`,
      kind: 'misconception',
      badge: { es: 'Concepto por Reforzar', en: 'Concept Check' },
      title: info ? info.title : { es: topMc.tag, en: topMc.tag },
      subtitle: info
        ? info.summary
        : {
            es: 'Repasa la lección y responde correctamente el quiz de seguimiento para resolverlo.',
            en: 'Review the linked lesson and pass its follow-up quiz to mark it resolved.',
          },
      ctaLabel: { es: 'Reforzar ahora', en: 'Review Now' },
      lessonId,
    });
  }

  // 2. Next recommended lesson on the learner's active path
  if (recommendedLesson) {
    items.push({
      id: `lesson:${recommendedLesson.lesson.id}`,
      kind: 'lesson',
      badge: { es: 'Siguiente Lección', en: 'Next Lesson' },
      title: recommendedLesson.lesson.title,
      subtitle: {
        es: `${recommendedLesson.track.title.es} · ${recommendedLesson.lesson.estimated_minutes} min`,
        en: `${recommendedLesson.track.title.en} · ${recommendedLesson.lesson.estimated_minutes} min`,
      },
      ctaLabel: { es: 'Abrir lección', en: 'Open Lesson' },
      lessonId: recommendedLesson.lesson.id,
    });
  }

  // 3. Pending PRIMM / Parsons puzzle (prefer active recommended track)
  const preferredTrackId = recommendedLesson?.track.id;
  const pendingParsons =
    PARSONS_ACTIVITIES.find(
      (act) => act.trackId === preferredTrackId && !pedagogy.parsonsProgress[act.id]?.completed,
    ) || PARSONS_ACTIVITIES.find((act) => !pedagogy.parsonsProgress[act.id]?.completed);

  if (pendingParsons) {
    items.push({
      id: `parsons:${pendingParsons.id}`,
      kind: 'parsons',
      badge: { es: 'PRIMM / Parsons', en: 'PRIMM / Parsons' },
      title: pendingParsons.title,
      subtitle: {
        es: 'Razonamiento guiado antes de escribir código completo desde cero.',
        en: 'Scaffolded code reading and ordering before full coding from scratch.',
      },
      ctaLabel: { es: 'Resolver puzzle', en: 'Solve Puzzle' },
      practiceTab: 'parsons',
    });
  }

  // 4. Track Exam readiness (>= 80% track lessons done & not passed yet), else Quantum Grader
  const trackById = new Map(tracks.map((tr) => [tr.id, tr]));
  const readyExamSummary = (progress?.tracks || []).find(
    (tp) => tp.percent >= 80 && !pedagogy.examResults?.[tp.track_id]?.passed,
  );
  if (readyExamSummary) {
    const tr = trackById.get(readyExamSummary.track_id);
    items.push({
      id: `exam:${readyExamSummary.track_id}`,
      kind: 'exam',
      badge: { es: 'Examen Listo', en: 'Exam Ready' },
      title: tr
        ? { es: `Examen de Fase: ${tr.title.es}`, en: `Track Exam: ${tr.title.en}` }
        : { es: `Examen: ${readyExamSummary.track_id}`, en: `Exam: ${readyExamSummary.track_id}` },
      subtitle: {
        es: `Llevas ${readyExamSummary.percent}% de este track completado. Valida conceptual + cuantitativo + código.`,
        en: `You completed ${readyExamSummary.percent}% of this track. Verify conceptual + quantitative + code.`,
      },
      ctaLabel: { es: 'Rendir examen', en: 'Take Exam' },
      practiceTab: 'exams',
    });
  } else if (
    progress?.practice &&
    progress.practice.exercises_passed < progress.practice.exercises_total
  ) {
    items.push({
      id: 'grader:next',
      kind: 'grader',
      badge: { es: 'Quantum Grader', en: 'Quantum Grader' },
      title: {
        es: `Retos autocalificados (${progress.practice.exercises_passed}/${progress.practice.exercises_total})`,
        en: `Autograded Coding Drills (${progress.practice.exercises_passed}/${progress.practice.exercises_total})`,
      },
      subtitle: {
        es: 'Practica circuitos Qiskit 2.x, Aer y algoritmos verificados con pruebas unitarias reales.',
        en: 'Practice Qiskit 2.x circuits, Aer simulation, and algorithms with real unit tests.',
      },
      ctaLabel: { es: 'Ir al Grader', en: 'Open Grader' },
      practiceTab: 'grader',
    });
  }

  // 5. Frontier Radar alert fallback if under 4 items
  const topAlert = alerts?.highlights?.[0];
  if (items.length < 4 && topAlert) {
    items.push({
      id: `radar:${topAlert.id}`,
      kind: 'radar',
      badge: { es: 'Radar Frontera', en: 'Frontier Radar' },
      title: { es: topAlert.title, en: topAlert.title },
      subtitle: {
        es: `${topAlert.source} · Impacto ${topAlert.impact_score}`,
        en: `${topAlert.source} · Impact ${topAlert.impact_score}`,
      },
      ctaLabel: { es: 'Explorar Radar', en: 'Open Radar' },
    });
  }

  return items.slice(0, 4);
}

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
