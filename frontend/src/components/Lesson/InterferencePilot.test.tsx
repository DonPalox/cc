import { fireEvent, render, screen } from '@testing-library/react';
import { useState } from 'react';
import { expect, it } from 'vitest';
import { LanguageProvider } from '../../i18n/LanguageContext';
import type { CheckpointRecord } from '../../utils/pedagogyStore';
import { InterferencePilot } from './InterferencePilot';
import { pilotKey, reviewDelay, reviewDue } from './interferenceSchedule';

it('waits for a prediction, provides feedback and checks the experimental design', () => {
  function Student() {
    const [records, setRecords] = useState<Record<string, CheckpointRecord>>({});
    return <LanguageProvider><InterferencePilot records={records} onContinue={() => {}}
      record={(_, id, answer, correct) => setRecords(prev => ({ ...prev,
        [pilotKey(id)]: { selectedOrigIdx: answer, correct, answeredAt: new Date().toISOString() },
      }))} /></LanguageProvider>;
  }
  render(<Student />);
  const click = (name: string) => fireEvent.click(screen.getByRole('button', {name}));
  click('Aplicar H');
  expect(screen.queryByText(/Resultado ideal/)).toBeNull();
  click('Mitad 0 y mitad 1');
  expect(screen.getByText(/100 % de 0/)).toBeTruthy();
  click('Cada H sortea un bit nuevo.');
  expect(screen.getByText(/Dos sorteos independientes/)).toBeTruthy();
  click('Los dos caminos hacia 1 tienen signos opuestos.');
  click('Medir directamente');
  click('Ambas dan 50/50');
  click('Comprobar experimento');
  expect(screen.getByText(/las mismas frecuencias/)).toBeTruthy();
  click('Aplicar H y medir');
  click('A siempre 0, B siempre 1');
  click('Comprobar experimento');
  expect(screen.getByText(/Experimento resuelto/)).toBeTruthy();
  expect(screen.queryByRole('heading', {name:'Reto de repaso'})).toBeNull();
});

it('opens the review at two weeks and removes the prompt after success', () => {
  const right = {correct:true, selectedOrigIdx:1, answeredAt:new Date(0).toISOString()};
  const records = {[pilotKey('transfer')]:right};
  expect(reviewDue(records, reviewDelay-1)).toBe(false);
  expect(reviewDue(records, reviewDelay)).toBe(true);
  expect(reviewDue({...records, [pilotKey('review')]:right}, reviewDelay)).toBe(false);
});
