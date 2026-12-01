import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import type { ChallengeProgressItem, CodingChallenge } from '../../types';
import {
  cancelPendingPedagogySync,
  computeLessonMastery,
  deterministicShuffle,
  hydratePedagogyFromServer,
  loadPedagogyState,
  mergePedagogyStates,
  savePedagogyState,
  type PedagogyState,
} from '../pedagogyStore';
import { api } from '../../api/client';

describe('pedagogyStore merge, mastery, sync & shuffle', () => {
  beforeEach(() => {
    window.localStorage.clear();
    vi.restoreAllMocks();
  });

  afterEach(() => {
    cancelPendingPedagogySync();
    vi.useRealTimers();
  });

  it('merges checkpoints, missions, challengeMeta, parsons, and misconceptions without losing mastery', () => {
    const a: PedagogyState = {
      onboarding: {
        completedAt: '2026-11-20T10:00:00Z',
        profileId: 'beginner',
        score: 2,
        totalQuestions: 5,
        recommendedLessonId: 'math-complex-braket',
        recommendedTracks: ['math'],
      },
      checkpoints: {
        'math-complex-braket:cp1': {
          selectedOrigIdx: 1,
          correct: true,
          answeredAt: '2026-11-20T10:01:00Z',
        },
      },
      missions: {
        'math-complex-braket:m1': {
          predictSelectedIdx: 0,
          predictCorrect: true,
          verified: true,
        },
      },
      challengeMeta: {
        'ex-1': { attempts: 1, hintsRevealed: 2, viewedSolution: false, autonomousPass: true },
      },
      parsonsProgress: {
        'p-1': { completed: true, attempts: 1, completedAt: '2026-11-20T10:05:00Z' },
      },
      misconceptions: {
        'bra-conjugation': {
          tag: 'bra-conjugation',
          count: 1,
          lastSeenAt: '2026-11-20T10:02:00Z',
          lessonId: 'math-complex-braket',
          resolved: false,
        },
      },
    };

    const b: PedagogyState = {
      onboarding: {
        completedAt: '2026-11-21T10:00:00Z',
        profileId: 'software-engineer',
        score: 4,
        totalQuestions: 5,
        recommendedLessonId: 'qm-single-qubit-bloch',
        recommendedTracks: ['qm'],
      },
      checkpoints: {
        'math-complex-braket:cp1': {
          selectedOrigIdx: 0,
          correct: false,
          answeredAt: '2026-11-21T09:00:00Z',
        },
        'math-complex-braket:cp2': {
          selectedOrigIdx: 2,
          correct: true,
          answeredAt: '2026-11-21T09:05:00Z',
        },
      },
      missions: {
        'math-complex-braket:m1': {
          explainText: 'Hermitian conjugation flips phase sign.',
          explainAck: true,
          completedAt: '2026-11-21T09:10:00Z',
        },
      },
      challengeMeta: {
        'ex-1': { attempts: 3, hintsRevealed: 1, viewedSolution: true, autonomousPass: false },
      },
      parsonsProgress: {
        'p-1': { completed: false, attempts: 2, completedAt: '' },
      },
      misconceptions: {
        'bra-conjugation': {
          tag: 'bra-conjugation',
          count: 1,
          lastSeenAt: '2026-11-21T09:15:00Z',
          lessonId: 'math-complex-braket',
          resolved: true,
        },
      },
    };

    const merged = mergePedagogyStates(a, b);
    expect(merged.onboarding?.profileId).toBe('software-engineer');
    expect(merged.checkpoints['math-complex-braket:cp1'].correct).toBe(true);
    expect(merged.checkpoints['math-complex-braket:cp2'].correct).toBe(true);
    expect(merged.missions['math-complex-braket:m1'].verified).toBe(true);
    expect(merged.missions['math-complex-braket:m1'].explainAck).toBe(true);
    expect(merged.challengeMeta['ex-1']).toEqual({
      attempts: 3,
      hintsRevealed: 2,
      viewedSolution: true,
      autonomousPass: true,
    });
    expect(merged.parsonsProgress['p-1'].completed).toBe(true);
    expect(merged.misconceptions['bra-conjugation'].resolved).toBe(true);
  });

  it('computes identical L0-L3 mastery from CodingChallenge[] and ChallengeProgressItem[]', () => {
    const ped: PedagogyState = {
      checkpoints: {
        'qm-single-qubit-bloch:cp1': { selectedOrigIdx: 0, correct: true, answeredAt: 'now' },
      },
      missions: {
        'qm-single-qubit-bloch:m1': {
          predictSelectedIdx: 0,
          predictCorrect: true,
          verified: true,
        },
      },
      challengeMeta: {
        'ex-bloch': { attempts: 1, hintsRevealed: 0, viewedSolution: false, autonomousPass: true },
      },
      parsonsProgress: {},
      misconceptions: {},
    };
    const progressEntry = {
      lesson_id: 'qm-single-qubit-bloch',
      completed: true,
      best_quiz_score: 90,
      attempts: 1,
      completed_at: '2026-11-20T00:00:00Z',
      updated_at: '2026-11-20T00:00:00Z',
    };
    const fullChallenge: CodingChallenge = {
      id: 'ex-bloch',
      kind: 'exercise',
      track_id: 'qm',
      lesson_id: 'qm-single-qubit-bloch',
      difficulty: 'beginner',
      estimated_minutes: 10,
      title: { es: 'T', en: 'T' },
      prompt: { es: 'P', en: 'P' },
      milestones: [],
      hints: [],
      starter_code: '',
      submission: {
        challenge_id: 'ex-bloch',
        passed: true,
        passed_tests: 1,
        total_tests: 1,
        attempts: 1,
        last_code: '',
        completed_at: '2026-11-20T00:00:00Z',
        updated_at: '2026-11-20T00:00:00Z',
      },
    };
    const summaryChallenge: ChallengeProgressItem = {
      challenge_id: 'ex-bloch',
      lesson_id: 'qm-single-qubit-bloch',
      passed: true,
      attempts: 1,
      passed_tests: 1,
      total_tests: 1,
    };

    const mFull = computeLessonMastery('qm-single-qubit-bloch', progressEntry, [fullChallenge], ped);
    const mSummary = computeLessonMastery(
      'qm-single-qubit-bloch',
      progressEntry,
      [summaryChallenge],
      ped,
    );
    expect(mFull.level).toBe(3);
    expect(mSummary).toEqual(mFull);
  });

  it('produces reproducible shuffles and hydrates cleanly from server', async () => {
    const s1 = deterministicShuffle(['A', 'B', 'C', 'D'], 'seed-key');
    const s2 = deterministicShuffle(['A', 'B', 'C', 'D'], 'seed-key');
    expect(s1).toEqual(s2);

    const getSpy = vi.spyOn(api, 'getPedagogyState').mockResolvedValue({
      state: {
        checkpoints: {
          'l1:cp': { selectedOrigIdx: 1, correct: true, answeredAt: '2026-11-24T00:00:00Z' },
        },
        missions: {},
        challengeMeta: {},
        parsonsProgress: {},
        misconceptions: {},
      },
      updated_at: '2026-11-24T00:00:00Z',
    });
    const putSpy = vi.spyOn(api, 'savePedagogyState').mockResolvedValue({
      state: {
        checkpoints: {},
        missions: {},
        challengeMeta: {},
        parsonsProgress: {},
        misconceptions: {},
      },
      updated_at: '2026-11-24T00:00:00Z',
    });

    const hydrated = await hydratePedagogyFromServer('usr-1', 'merge');
    expect(getSpy).toHaveBeenCalledTimes(1);
    expect(putSpy).not.toHaveBeenCalled();
    expect(hydrated.checkpoints['l1:cp'].correct).toBe(true);
    expect(loadPedagogyState('usr-1').checkpoints['l1:cp'].correct).toBe(true);

    vi.useFakeTimers();
    savePedagogyState('usr-1', hydrated);
    cancelPendingPedagogySync();
    vi.advanceTimersByTime(1000);
    expect(putSpy).not.toHaveBeenCalled();
  });

  it('isolates pedagogy state across alternating students and never syncs default bucket', async () => {
    const getSpy = vi.spyOn(api, 'getPedagogyState');
    const putSpy = vi.spyOn(api, 'savePedagogyState').mockResolvedValue({
      state: {
        checkpoints: {},
        missions: {},
        challengeMeta: {},
        parsonsProgress: {},
        misconceptions: {},
      },
      updated_at: '2026-11-24T00:00:00Z',
    });

    vi.useFakeTimers();
    savePedagogyState(undefined, {
      checkpoints: {
        'default-lesson:cp0': {
          selectedOrigIdx: 0,
          correct: true,
          answeredAt: '2026-11-24T00:00:00Z',
        },
      },
      missions: {},
      challengeMeta: {},
      parsonsProgress: {},
      misconceptions: {},
    });
    vi.advanceTimersByTime(1000);
    expect(putSpy).not.toHaveBeenCalled();

    const emptyHydrated = await hydratePedagogyFromServer('' as unknown as string);
    expect(getSpy).not.toHaveBeenCalled();
    expect(emptyHydrated.checkpoints).toEqual({});

    // Student A logs in and saves progress
    getSpy.mockResolvedValueOnce({
      state: {
        checkpoints: {
          'lesson-a:cp1': { selectedOrigIdx: 1, correct: true, answeredAt: '2026-11-24T01:00:00Z' },
        },
        missions: {},
        challengeMeta: {},
        parsonsProgress: {},
        misconceptions: {},
      },
      updated_at: '2026-11-24T01:00:00Z',
    });
    await hydratePedagogyFromServer('stu-a', 'merge');
    savePedagogyState('stu-a', {
      ...loadPedagogyState('stu-a'),
      checkpoints: {
        ...loadPedagogyState('stu-a').checkpoints,
        'lesson-a:cp2': { selectedOrigIdx: 2, correct: true, answeredAt: '2026-11-24T01:05:00Z' },
      },
    });
    cancelPendingPedagogySync();

    // Student B logs in on the same browser
    getSpy.mockResolvedValueOnce({
      state: {
        checkpoints: {
          'lesson-b:cp1': { selectedOrigIdx: 0, correct: true, answeredAt: '2026-11-24T02:00:00Z' },
        },
        missions: {},
        challengeMeta: {},
        parsonsProgress: {},
        misconceptions: {},
      },
      updated_at: '2026-11-24T02:00:00Z',
    });
    const stuB = await hydratePedagogyFromServer('stu-b', 'merge');
    expect(Object.keys(stuB.checkpoints)).toEqual(['lesson-b:cp1']);
    expect(stuB.checkpoints['lesson-a:cp1']).toBeUndefined();
    expect(stuB.checkpoints['default-lesson:cp0']).toBeUndefined();
    expect(Object.keys(loadPedagogyState('stu-b').checkpoints)).toEqual(['lesson-b:cp1']);
    expect(putSpy).not.toHaveBeenCalled();
  });
});
