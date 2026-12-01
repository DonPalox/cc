import type { CheckpointRecord } from '../../utils/pedagogyStore';

export const pilotId = 'interference-pilot';
export const pilotLesson = 'math-visual-intuition';
export const pilotKey = (step: string) => `${pilotId}:${step}`;
export const reviewDelay = 14 * 24 * 60 * 60 * 1000;

export function reviewDue(records: Record<string, CheckpointRecord>, now = Date.now()) {
  const transfer = records[pilotKey('transfer')];
  return Boolean(transfer?.correct && !records[pilotKey('review')]?.correct
    && now >= Date.parse(transfer.answeredAt) + reviewDelay);
}
