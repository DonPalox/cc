import { describe, expect, it } from 'vitest';
import type { ProgressSummary, TrackSummary } from '../../types';
import { buildVerifiablePortfolio } from '../portfolioCertificate';

const tracks: TrackSummary[] = [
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
        title: { es: 'Complejos', en: 'Complex' },
        summary: { es: 'Sum', en: 'Sum' },
        difficulty: 'beginner',
        estimated_minutes: 45,
        prerequisites: [],
        tags: [],
      },
    ],
  },
];

const progress: ProgressSummary = {
  overall: { completed: 1, total: 1, percent: 100, avg_quiz_score: 95 },
  tracks: [{ track_id: 'core-pre0', completed: 1, total: 1, percent: 100 }],
  lessons: [],
  practice: {
    exercises_passed: 3,
    exercises_total: 48,
    capstones_passed: 1,
    capstones_total: 22,
    flashcards_due: 0,
    flashcards_mastered: 0,
    flashcards_total: 0,
  },
  circuits: [],
  notes: [],
};

describe('buildVerifiablePortfolio', () => {
  it('computes stable verification digest, completed tracks, exams, and excludes flashcards', async () => {
    const args: Parameters<typeof buildVerifiablePortfolio>[0] = {
      tracks,
      progress,
      pedagogy: {
        checkpoints: {},
        missions: { 'pre0-complex-argand:m1': { completedAt: '2026-11-25T00:00:00Z', verified: true, explainAck: true } },
        challengeMeta: { ex1: { attempts: 1, hintsRevealed: 0, viewedSolution: false, autonomousPass: true } },
        parsonsProgress: { p1: { completed: true, attempts: 1, completedAt: '2026-11-25T00:00:00Z' } },
        misconceptions: {},
        examResults: { 'core-pre0': { passed: true, bestScore: 92, attempts: 1, passedAt: '2026-11-25T01:00:00Z', updatedAt: '2026-11-25T01:00:00Z' } },
      },
      user: {
        id: 'u1',
        username: 'ada',
        display_name: 'Ada Lovelace',
        role: 'learner',
        cohort_id: 'coh-quantum-2026',
      },
      issuedAt: '2026-11-25T12:00:00.000Z',
    };

    const a = await buildVerifiablePortfolio(args);
    const b = await buildVerifiablePortfolio(args);

    expect(a.digest).toBe(b.digest);
    expect(a.digest).toMatch(/^(sha256|fnv1a):[0-9a-f]+$/);
    expect(a.payload.learner.cohort_name).toBe('coh-quantum-2026');
    expect(a.payload.completed_tracks).toHaveLength(1);
    expect(a.payload.passed_exams).toEqual([
      { track_id: 'core-pre0', best_score: 92, passed_at: '2026-11-25T01:00:00Z' },
    ]);
    expect(a.payload.metrics.autonomous_passes).toBe(1);
    expect(a.canonicalJson.toLowerCase()).not.toContain('flashcard');
  });
});
