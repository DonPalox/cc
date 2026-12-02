import { describe, expect, it } from 'vitest';
import type { ProgressSummary, TrackSummary } from '../../../types';
import { buildDailyStudyQueue } from '../buildDailyStudyQueue';

const sampleTracks: TrackSummary[] = [
  {
    id: 'core-pre0',
    category: 'core',
    phase_order: -1,
    title: { es: 'Pre-Fase 0', en: 'Pre-Phase 0' },
    subtitle: { es: 'Sub', en: 'Sub' },
    description: { es: 'Desc', en: 'Desc' },
    badge: 'PRE-0',
    color_token: 'cyan',
    prerequisites: [],
    lessons: [
      {
        id: 'pre0-complex-argand',
        track_id: 'core-pre0',
        order: 1,
        title: { es: 'Complejos y Argand', en: 'Complex Numbers' },
        summary: { es: 'Sum', en: 'Sum' },
        difficulty: 'beginner',
        estimated_minutes: 45,
        prerequisites: [],
        tags: [],
      },
    ],
  },
];

const sampleProgress: ProgressSummary = {
  overall: { completed: 1, total: 1, percent: 100, avg_quiz_score: 90 },
  tracks: [{ track_id: 'core-pre0', completed: 1, total: 1, percent: 100 }],
  lessons: [
    {
      lesson_id: 'pre0-complex-argand',
      completed: true,
      best_quiz_score: 90,
      attempts: 1,
      completed_at: '2026-11-25T10:00:00Z',
      updated_at: '2026-11-25T10:00:00Z',
    },
  ],
  practice: {
    exercises_passed: 2,
    exercises_total: 48,
    capstones_passed: 0,
    capstones_total: 22,
    flashcards_due: 0,
    flashcards_mastered: 0,
    flashcards_total: 0,
  },
  circuits: [],
  notes: [],
};

describe('buildDailyStudyQueue', () => {
  it('prioritizes unresolved misconceptions, pending PRIMM, and ready track exams with zero flashcards', () => {
    const queue = buildDailyStudyQueue({
      tracks: sampleTracks,
      progress: sampleProgress,
      pedagogy: {
        checkpoints: {},
        missions: {},
        challengeMeta: {},
        parsonsProgress: {},
        misconceptions: {
          'phase-kickback': {
            tag: 'phase-kickback',
            count: 3,
            lastSeenAt: '2026-11-25T12:00:00Z',
            lessonId: 'qm-two-qubit-kickback',
            resolved: false,
          },
        },
        examResults: {},
      },
      recommendedLesson: {
        track: sampleTracks[0],
        lesson: sampleTracks[0].lessons[0],
      },
    });

    expect(queue.length).toBeLessThanOrEqual(4);
    expect(queue[0]?.kind).toBe('misconception');
    expect(queue[0]?.lessonId).toBe('qm-two-qubit-kickback');
    expect(queue.some((item) => item.kind === 'parsons')).toBe(true);
    expect(queue.some((item) => item.kind === 'exam')).toBe(true);
    expect(JSON.stringify(queue).toLowerCase()).not.toContain('flashcard');
  });
});
