import { render, screen } from '@testing-library/react';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import App from '../App';
import { LanguageProvider } from '../i18n/LanguageContext';
import { api } from '../api/client';
import type { LessonDetail, TrackSummary } from '../types';

const cachedTrack: TrackSummary = {
  id: 'math',
  category: 'core',
  phase_order: 1,
  title: { es: 'Matemáticas', en: 'Mathematics' },
  subtitle: { es: 'Subtítulo', en: 'Subtitle' },
  description: { es: 'Fundamentos', en: 'Foundations' },
  badge: '01',
  color_token: 'cyan',
  prerequisites: [],
  lessons: [
    {
      id: 'math-complex-braket',
      track_id: 'math',
      order: 1,
      title: { es: 'Complejos y Bra-Ket', en: 'Complex Numbers and Bra-Ket' },
      summary: { es: 'Resumen', en: 'Summary' },
      estimated_minutes: 15,
      difficulty: 'beginner',
      prerequisites: [],
      tags: ['math'],
    },
  ],
};

const cachedLesson: LessonDetail = {
  ...cachedTrack.lessons[0],
  learning_objectives: [{ es: 'Objetivo', en: 'Objective' }],
  sections: [
    {
      title: { es: 'Sección en caché', en: 'Cached section' },
      body: { es: 'Contenido disponible sin conexión.', en: 'Content available offline.' },
      equations: [],
      code_example: null,
      callout: null,
    },
  ],
  lab: {
    kind: 'circuit',
    preset_id: null,
    title: { es: 'Lab', en: 'Lab' },
    instructions: { es: 'Instrucciones', en: 'Instructions' },
  },
  quiz: [],
  references: [],
};

describe('App offline read-only fallback', () => {
  beforeEach(() => {
    vi.restoreAllMocks();
    window.history.pushState(null, '', '/lessons/math-complex-braket');
  });

  it('opens a cached lesson in read-only mode when server is unreachable', async () => {
    vi.spyOn(api, 'getAuthSession').mockRejectedValue(new TypeError('Failed to fetch'));
    vi.spyOn(api, 'getTracks').mockResolvedValue({ tracks: [cachedTrack] });
    vi.spyOn(api, 'getLesson').mockResolvedValue({
      lesson: cachedLesson,
      related_radar: [],
      related_micro_lessons: [],
    });
    vi.spyOn(api, 'getChallenges').mockRejectedValue(new TypeError('Failed to fetch'));

    render(
      <LanguageProvider>
        <App />
      </LanguageProvider>,
    );

    expect(
      await screen.findByText(/Modo sin conexión \(solo lectura\)|Offline read-only mode/i),
    ).toBeTruthy();
    expect(
      await screen.findByText(
        /Contenido disponible sin conexión|Content available offline/i,
        {},
        { timeout: 10000 },
      ),
    ).toBeTruthy();
    expect(screen.queryByText(/No se pudo conectar con el servidor|Could not reach QuantaAtlas server/i)).toBeNull();
  }, 15000);
});
