import type { AuthUser, ProgressSummary, TrackSummary } from '../types';
import type { PedagogyState } from './pedagogyStore';

export interface VerifiablePortfolioPayload {
  schema_version: 'quanta-atlas-portfolio-v1';
  issued_at: string;
  learner: {
    display_name: string;
    username: string;
    role: string;
    cohort_name: string;
  };
  metrics: {
    lessons_completed: number;
    lessons_total: number;
    completion_percent: number;
    avg_quiz_score: number;
    exercises_passed: number;
    exercises_total: number;
    capstones_passed: number;
    capstones_total: number;
    autonomous_passes: number;
    poe_missions_completed: number;
    parsons_completed: number;
    misconceptions_resolved: number;
  };
  completed_tracks: Array<{
    id: string;
    title_es: string;
    title_en: string;
    badge: string;
    lessons_count: number;
  }>;
  passed_exams: Array<{
    track_id: string;
    best_score: number;
    passed_at: string;
  }>;
}

export interface VerifiablePortfolioBundle {
  payload: VerifiablePortfolioPayload;
  canonicalJson: string;
  algorithm: 'SHA-256' | 'FNV-1a';
  digest: string;
}

function fnv1aHex(input: string): string {
  let h1 = 0x811c9dc5;
  let h2 = 0x811c9dc5;
  for (let i = 0; i < input.length; i++) {
    const ch = input.charCodeAt(i);
    h1 ^= ch;
    h1 = Math.imul(h1, 0x01000193);
    h2 ^= ch ^ (i & 0xff);
    h2 = Math.imul(h2, 0x01000193);
  }
  const part1 = (h1 >>> 0).toString(16).padStart(8, '0');
  const part2 = (h2 >>> 0).toString(16).padStart(8, '0');
  return `${part1}${part2}`;
}

export async function computePortfolioDigest(
  canonicalJson: string,
): Promise<{ algorithm: 'SHA-256' | 'FNV-1a'; digest: string }> {
  try {
    if (typeof globalThis.crypto?.subtle?.digest === 'function') {
      const encoded = new TextEncoder().encode(canonicalJson);
      const buf = await globalThis.crypto.subtle.digest('SHA-256', encoded);
      const hex = Array.from(new Uint8Array(buf))
        .map((b) => b.toString(16).padStart(2, '0'))
        .join('');
      return { algorithm: 'SHA-256', digest: `sha256:${hex}` };
    }
  } catch {
    // Fall back cleanly if Web Crypto is unavailable in insecure contexts
  }
  return { algorithm: 'FNV-1a', digest: `fnv1a:${fnv1aHex(canonicalJson)}` };
}

export async function buildVerifiablePortfolio(args: {
  tracks: TrackSummary[];
  progress: ProgressSummary | null;
  pedagogy: PedagogyState;
  user?: AuthUser | null;
  issuedAt?: string;
}): Promise<VerifiablePortfolioBundle> {
  const { tracks, progress, pedagogy, user, issuedAt } = args;

  const trackProgressMap = new Map(
    (progress?.tracks || []).map((tp) => [tp.track_id, tp]),
  );

  const completedTracks = tracks
    .filter((tr) => {
      const tp = trackProgressMap.get(tr.id);
      return tp ? tp.total > 0 && tp.completed >= tp.total : false;
    })
    .map((tr) => ({
      id: tr.id,
      title_es: tr.title.es,
      title_en: tr.title.en,
      badge: tr.badge,
      lessons_count: tr.lessons.length,
    }));

  const passedExams = Object.entries(pedagogy.examResults || {})
    .filter(([, rec]) => rec.passed)
    .sort(([a], [b]) => a.localeCompare(b))
    .map(([trackId, rec]) => ({
      track_id: trackId,
      best_score: rec.bestScore,
      passed_at: rec.passedAt || rec.updatedAt || '',
    }));

  const autonomousPasses = Object.values(pedagogy.challengeMeta).filter(
    (m) => m.autonomousPass,
  ).length;
  const poeMissionsCompleted = Object.values(pedagogy.missions).filter(
    (m) => Boolean(m.completedAt) || (Boolean(m.verified) && Boolean(m.explainAck)),
  ).length;
  const parsonsCompleted = Object.values(pedagogy.parsonsProgress).filter(
    (p) => p.completed,
  ).length;
  const misconceptionsResolved = Object.values(pedagogy.misconceptions).filter(
    (mc) => mc.resolved,
  ).length;

  const payload: VerifiablePortfolioPayload = {
    schema_version: 'quanta-atlas-portfolio-v1',
    issued_at: issuedAt || new Date().toISOString(),
    learner: {
      display_name: user?.display_name || 'Local Scholar',
      username: user?.username || 'local',
      role: user?.role || 'learner',
      cohort_name: user?.cohort_id || '',
    },
    metrics: {
      lessons_completed: progress?.overall.completed ?? 0,
      lessons_total: progress?.overall.total ?? 0,
      completion_percent: progress?.overall.percent ?? 0,
      avg_quiz_score: progress?.overall.avg_quiz_score ?? 0,
      exercises_passed: progress?.practice?.exercises_passed ?? 0,
      exercises_total: progress?.practice?.exercises_total ?? 0,
      capstones_passed: progress?.practice?.capstones_passed ?? 0,
      capstones_total: progress?.practice?.capstones_total ?? 0,
      autonomous_passes: autonomousPasses,
      poe_missions_completed: poeMissionsCompleted,
      parsons_completed: parsonsCompleted,
      misconceptions_resolved: misconceptionsResolved,
    },
    completed_tracks: completedTracks,
    passed_exams: passedExams,
  };

  const canonicalJson = JSON.stringify(payload);
  const { algorithm, digest } = await computePortfolioDigest(canonicalJson);
  return { payload, canonicalJson, algorithm, digest };
}
