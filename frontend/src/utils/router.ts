import type { ActiveRoute } from '../components/Layout/TopNav';
import type { LabTabId } from '../components/Labs/LabsView';
import type { PracticeTab } from '../components/Practice/PracticeView';

export type AppLocation =
  | { route: 'roadmap' }
  | { route: 'lesson'; lessonId: string }
  | { route: 'practice'; practiceTab: PracticeTab; challengeId: string | null }
  | { route: 'labs'; labId: LabTabId }
  | { route: 'hardware' }
  | { route: 'radar' }
  | { route: 'instructor' };

const VALID_LABS = new Set<LabTabId>([
  'linear',
  'bloch',
  'circuit',
  'surface_code',
  'bb84',
  'variational',
  'sandbox',
  'qmigrate',
]);

const VALID_PRACTICE_TABS = new Set<PracticeTab>([
  'grader',
  'parsons',
  'capstones',
  'exams',
]);

function safeDecodeURIComponent(segment: string): string {
  try {
    return decodeURIComponent(segment);
  } catch {
    return segment;
  }
}

export function parseLocation(pathname: string): AppLocation {
  const parts = pathname
    .split('/')
    .map((p) => safeDecodeURIComponent(p))
    .filter(Boolean);

  if (parts.length === 0) return { route: 'roadmap' };

  const head = parts[0];
  if (head === 'lessons' && parts[1]) {
    return { route: 'lesson', lessonId: parts[1] };
  }
  if (head === 'labs') {
    const candidate = parts[1] as LabTabId;
    return {
      route: 'labs',
      labId: VALID_LABS.has(candidate) ? candidate : 'circuit',
    };
  }
  if (head === 'practice') {
    const tabCandidate = parts[1] as PracticeTab;
    const practiceTab: PracticeTab = VALID_PRACTICE_TABS.has(tabCandidate)
      ? tabCandidate
      : 'grader';
    return {
      route: 'practice',
      practiceTab,
      challengeId: parts[2] || null,
    };
  }
  if (head === 'hardware') return { route: 'hardware' };
  if (head === 'radar') return { route: 'radar' };
  if (head === 'instructor') return { route: 'instructor' };

  return { route: 'roadmap' };
}

export function buildPath(loc: AppLocation): string {
  switch (loc.route) {
    case 'roadmap':
      return '/';
    case 'lesson':
      return `/lessons/${encodeURIComponent(loc.lessonId)}`;
    case 'labs':
      return `/labs/${loc.labId}`;
    case 'practice':
      return loc.challengeId
        ? `/practice/${loc.practiceTab}/${encodeURIComponent(loc.challengeId)}`
        : `/practice/${loc.practiceTab}`;
    case 'hardware':
      return '/hardware';
    case 'radar':
      return '/radar';
    case 'instructor':
      return '/instructor';
  }
}

export function routeFromNav(navRoute: ActiveRoute): AppLocation {
  if (navRoute === 'labs') return { route: 'labs', labId: 'circuit' };
  if (navRoute === 'practice') return { route: 'practice', practiceTab: 'grader', challengeId: null };
  if (navRoute === 'hardware') return { route: 'hardware' };
  if (navRoute === 'radar') return { route: 'radar' };
  if (navRoute === 'instructor') return { route: 'instructor' };
  return { route: 'roadmap' };
}
