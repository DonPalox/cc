import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { LanguageProvider } from '../../../i18n/LanguageContext';
import type { LabMission } from '../../../types';
import { loadPedagogyState } from '../../../utils/pedagogyStore';
import { LabMissionsPanel } from '../LabMissionsPanel';

vi.mock('../../../api/client', () => ({
  api: {
    savePedagogyState: vi.fn().mockResolvedValue({ state: {}, updated_at: '' }),
  },
}));

const BLOCH_MISSION: LabMission = {
  id: 'm1',
  title: { es: 'Misión Superposición', en: 'Superposition Mission' },
  poe_predict_prompt: { es: '¿A dónde apunta H|0⟩?', en: 'Where does H|0⟩ point?' },
  poe_predict_options: [
    { es: 'Al eje +X (|+⟩)', en: 'Along +X axis (|+⟩)' },
    { es: 'Al polo sur −Z (|1⟩)', en: 'Along south pole −Z (|1⟩)' },
  ],
  poe_predict_correct: 0,
  goal: { es: 'Aplica H en Bloch', en: 'Apply H on Bloch sphere' },
  verify_kind: 'bloch_target',
  verify_target: { target: [1, 0, 0], tolerance: 0.2 },
  explain_prompt: { es: 'Resume la interferencia.', en: 'Summarize interference.' },
};

describe('LabMissionsPanel POE workflow', () => {
  beforeEach(() => {
    window.localStorage.clear();
  });

  it('unlocks Observe after Predict, auto-verifies when liveState satisfies target, and saves Explain', async () => {
    const { rerender } = render(
      <LanguageProvider>
        <LabMissionsPanel
          lessonId="qm-single-qubit-bloch"
          missions={[BLOCH_MISSION]}
          liveState={{ bloch: { x: 0, y: 0, z: 1, purity: 1, history: [] } }}
          userId="test-u1"
        />
      </LanguageProvider>,
    );

    expect(screen.getByText(/1\/3/)).toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: /\+X/ }));
    expect(screen.getByText(/2\/3/)).toBeInTheDocument();

    rerender(
      <LanguageProvider>
        <LabMissionsPanel
          lessonId="qm-single-qubit-bloch"
          missions={[BLOCH_MISSION]}
          liveState={{ bloch: { x: 1, y: 0, z: 0, purity: 1, history: ['H'] } }}
          userId="test-u1"
        />
      </LanguageProvider>,
    );

    await waitFor(() =>
      expect(screen.getByText(/POE Verificada|POE Mission Verified/i)).toBeInTheDocument(),
    );

    const textbox = screen.getByRole('textbox');
    fireEvent.change(textbox, { target: { value: 'H rotates |0> around X+Z diagonal onto +X.' } });
    fireEvent.click(screen.getByRole('button', { name: /Guardar síntesis|Save synthesis/i }));

    const saved = loadPedagogyState('test-u1');
    expect(saved.missions['qm-single-qubit-bloch:m1']?.verified).toBe(true);
    expect(saved.missions['qm-single-qubit-bloch:m1']?.explainAck).toBe(true);
    expect(saved.missions['qm-single-qubit-bloch:m1']?.explainText).toContain('+X');
  });
});
