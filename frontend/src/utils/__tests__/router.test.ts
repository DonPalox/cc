import { describe, expect, it } from 'vitest';
import { buildPath, parseLocation, routeFromNav } from '../router';

describe('SPA router parseLocation / buildPath / routeFromNav', () => {
  it('parses root and static routes cleanly', () => {
    expect(parseLocation('/')).toEqual({ route: 'roadmap' });
    expect(parseLocation('/hardware')).toEqual({ route: 'hardware' });
    expect(parseLocation('/radar')).toEqual({ route: 'radar' });
    expect(parseLocation('/instructor')).toEqual({ route: 'instructor' });
    expect(parseLocation('/unknown-path')).toEqual({ route: 'roadmap' });
  });

  it('parses deep links for lessons and labs with validation', () => {
    expect(parseLocation('/lessons/math-complex-braket')).toEqual({
      route: 'lesson',
      lessonId: 'math-complex-braket',
    });
    expect(parseLocation('/labs/bloch')).toEqual({ route: 'labs', labId: 'bloch' });
    expect(parseLocation('/labs/qmigrate')).toEqual({ route: 'labs', labId: 'qmigrate' });
    expect(parseLocation('/labs/nonexistent')).toEqual({ route: 'labs', labId: 'circuit' });
  });

  it('retires legacy flashcards route cleanly by falling back to grader', () => {
    expect(parseLocation('/practice/flashcards')).toEqual({
      route: 'practice',
      practiceTab: 'grader',
      challengeId: null,
    });
    expect(parseLocation('/practice/parsons')).toEqual({
      route: 'practice',
      practiceTab: 'parsons',
      challengeId: null,
    });
    expect(parseLocation('/practice/capstones/cap-qec')).toEqual({
      route: 'practice',
      practiceTab: 'capstones',
      challengeId: 'cap-qec',
    });
  });

  it('round-trips locations via buildPath and maps TopNav entries via routeFromNav', () => {
    const locs = [
      { route: 'roadmap' as const },
      { route: 'lesson' as const, lessonId: 'qec-stabilizers-basics' },
      { route: 'labs' as const, labId: 'surface_code' as const },
      { route: 'practice' as const, practiceTab: 'grader' as const, challengeId: 'ex-1' },
      { route: 'hardware' as const },
      { route: 'radar' as const },
      { route: 'instructor' as const },
    ];
    for (const loc of locs) {
      expect(parseLocation(buildPath(loc))).toEqual(loc);
    }
    expect(routeFromNav('labs')).toEqual({ route: 'labs', labId: 'circuit' });
    expect(routeFromNav('practice')).toEqual({
      route: 'practice',
      practiceTab: 'grader',
      challengeId: null,
    });
    expect(routeFromNav('instructor')).toEqual({ route: 'instructor' });
  });
});
