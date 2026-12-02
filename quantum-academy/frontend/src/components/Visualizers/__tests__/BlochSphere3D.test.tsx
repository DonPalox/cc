import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { LanguageProvider } from '../../../i18n/LanguageContext';
import { BlochSphere3D } from '../BlochSphere3D';

function mockReducedMotion(matches: boolean) {
  window.matchMedia = vi.fn().mockImplementation((query: string) => ({
    matches: query.includes('prefers-reduced-motion: reduce') ? matches : false,
    media: query,
    onchange: null,
    addListener: vi.fn(),
    removeListener: vi.fn(),
    addEventListener: vi.fn(),
    removeEventListener: vi.fn(),
    dispatchEvent: vi.fn(),
  }));
}

describe('BlochSphere3D component', () => {
  afterEach(() => {
    mockReducedMotion(false);
    vi.restoreAllMocks();
  });

  it('computes exact SU(2) coordinates for |0>, H, X, S and supports reset and keyboard camera', async () => {
    mockReducedMotion(true);
    const states: Array<{ x: number; y: number; z: number; purity: number; history: string[] }> = [];
    render(
      <LanguageProvider>
        <BlochSphere3D onStateChange={(p) => states.push(p)} />
      </LanguageProvider>,
    );

    await waitFor(() => expect(states.length).toBeGreaterThanOrEqual(1));
    expect(states[states.length - 1].z).toBeCloseTo(1, 3);

    fireEvent.click(screen.getByRole('button', { name: 'H' }));
    await waitFor(() => expect(states[states.length - 1].x).toBeCloseTo(1, 3));
    expect(states[states.length - 1].z).toBeCloseTo(0, 3);

    fireEvent.click(screen.getByRole('button', { name: 'S' }));
    await waitFor(() => expect(states[states.length - 1].y).toBeCloseTo(1, 3));
    expect(states[states.length - 1].x).toBeCloseTo(0, 3);

    fireEvent.click(screen.getByRole('button', { name: /\|0⟩/ }));
    await waitFor(() => expect(states[states.length - 1].z).toBeCloseTo(1, 3));
    fireEvent.click(screen.getByRole('button', { name: 'X' }));
    await waitFor(() => expect(states[states.length - 1].z).toBeCloseTo(-1, 3));

    const canvasWrap = screen.getByRole('application');
    fireEvent.keyDown(canvasWrap, { key: 'ArrowRight' });
    fireEvent.keyDown(canvasWrap, { key: 'Home' });
    expect(canvasWrap).toHaveAttribute('tabIndex', '0');
  });
});
