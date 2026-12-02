import { useState } from 'react';
import { useLanguage } from '../../i18n/LanguageContext';
import type { CheckpointRecord } from '../../utils/pedagogyStore';
import { pilotId, pilotKey, reviewDelay, reviewDue } from './interferenceSchedule';

type Props = {
  records: Record<string, CheckpointRecord>;
  record: (lesson: string, id: string, answer: number, correct: boolean) => void;
  onContinue: () => void;
};

export function InterferencePilot({ records, record, onContinue }: Props) {
  const { lang } = useLanguage();
  const tr = (es: string, en: string) => lang === 'es' ? es : en;
  const [applied, setApplied] = useState(false);
  const [method, setMethod] = useState<number | null>(null);
  const [prediction, setPrediction] = useState<number | null>(null);
  const get = (id: string) => records[pilotKey(id)];
  const save = (id: string, answer: number, correct: boolean) => record(pilotId, id, answer, correct);
  const first = get('prediction');
  const reason = get('reason');
  const transfer = get('transfer');
  const review = get('review');
  const options = (labels: string[], choose: (index: number) => void, selected?: number | null) => (
    <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
      {labels.map((label, i) => <button key={label} type="button"
        className={selected === i ? 'btn-primary' : 'btn-secondary'}
        aria-pressed={selected === undefined ? undefined : selected === i}
        onClick={() => choose(i)}>{label}</button>)}
    </div>
  );
  const outcomes = [tr('Siempre 0', 'Always 0'), tr('Mitad 0 y mitad 1', 'Half 0 and half 1'), tr('Siempre 1', 'Always 1')];
  const due = reviewDue(records);
  return <section className="card-panel" aria-labelledby="pilot-title">
    <h2 id="pilot-title">{tr('¿Qué hace una segunda puerta?', 'What does a second gate do?')}</h2>
    <div aria-live="polite">
    {!first && <>
      <p>{tr('Experimento de 5 minutos. Prepará un qubit en 0. H es una operación reversible que cambia su estado.', 'Five-minute experiment. Prepare a qubit in 0. H is a reversible operation that changes its state.')}</p>
      {!applied ? <button className="btn-primary" onClick={() => setApplied(true)}>{tr('Aplicar H', 'Apply H')}</button> : <>
        <p><code>|0⟩ → H</code></p>
        <p>{tr('Si midiéramos ahora, 0 y 1 tendrían un 50 % de probabilidad cada uno. Seguimos sin medir. ¿Qué esperás si aplicamos otra H y recién entonces medimos?', 'A measurement now would give 0 and 1 with 50% probability each. Leave the qubit unmeasured. What if we apply another H and then measure?')}</p>
        {options(outcomes, i => save('prediction', i, i === 0))}
      </>}
    </>}
    {first && !reason?.correct && <>
      <p><code>|0⟩ → H → H → {tr('medir', 'measure')}</code></p>
      <p>{tr('Tu predicción', 'Your prediction')}: {outcomes[first.selectedOrigIdx]}. {tr('Resultado ideal: 100 % de 0.', 'Ideal result: 100% probability of 0.')}</p>
      <p>{tr('Seguí los dos caminos hasta cada salida. Sus amplitudes se suman antes de calcular la probabilidad.', 'Trace the two paths to each output. Their amplitudes add before you calculate probability.')}</p>
      <p><code>0: +½ + ½ = 1 · 1: +½ − ½ = 0</code></p>
      <p>{tr('¿Por qué desaparece la salida 1?', 'Why does output 1 disappear?')}</p>
      {options([tr('Cada H sortea un bit nuevo.', 'Each H draws a fresh random bit.'), tr('Los dos caminos hacia 1 tienen signos opuestos.', 'The two paths to 1 have opposite signs.')], i => save('reason', i, i === 1))}
      {reason && <p>{tr('Dos sorteos independientes seguirían dando 50/50. Mirá los signos en la columna de la salida 1 y volvé a elegir.', 'Two independent draws would still give 50/50. Check the signs for output 1 and try again.')}</p>}
    </>}
    {reason?.correct && !transfer?.correct && <>
      <h3>{tr('Distinguí dos preparaciones', 'Distinguish two preparations')}</h3>
      <p>{tr('A tiene amplitudes (+1, +1)/√2. B tiene (+1, −1)/√2. Si medís directamente, ambas dan 50/50. Elegí un experimento y anticipá el resultado.', 'A has amplitudes (+1, +1)/√2. B has (+1, −1)/√2. Both give 50/50 when measured directly. Choose an experiment and predict its result.')}</p>
      {options([tr('Medir directamente', 'Measure directly'), tr('Aplicar H y medir', 'Apply H and measure')], setMethod, method)}
      <p>{tr('¿Qué observarías al repetirlo?', 'What would repeated trials show?')}</p>
      {options([tr('Ambas dan 50/50', 'Both give 50/50'), tr('A siempre 0, B siempre 1', 'A always 0, B always 1'), tr('A siempre 1, B siempre 0', 'A always 1, B always 0')], setPrediction, prediction)}
      <p><button className="btn-primary" disabled={method === null || prediction === null} onClick={() => {
        if (method === null || prediction === null) return;
        const answer = method * 3 + prediction;
        if (!get('first-transfer')) save('first-transfer', answer, answer === 4);
        save('transfer', answer, answer === 4);
      }}>{tr('Comprobar experimento', 'Check experiment')}</button></p>
      {transfer && <p>{transfer.selectedOrigIdx < 3
        ? tr('Al medir directamente, ambas preparaciones dan las mismas frecuencias. Buscá una operación que convierta el signo en una diferencia observable.', 'Direct measurement gives identical frequencies. Find an operation that converts the sign into an observable difference.')
        : tr('Después de H, la amplitud de 0 es (a+b)/√2 y la de 1 es (a−b)/√2. Probá con los signos de A y de B.', 'After H, output 0 has amplitude (a+b)/√2 and output 1 has (a−b)/√2. Try the signs for A and B.')}</p>}
    </>}
    {transfer?.correct && <>
      <p>{tr('Experimento resuelto. H reúne los caminos de A en 0 y los de B en 1. Una diferencia de signo se volvió medible.', 'Experiment solved. H combines the paths of A at 0 and those of B at 1. A sign difference became measurable.')}</p>
      {!review && !due && <p>{tr('Tu reto de repaso aparecerá en el mapa el', 'Your review will appear on the map on')} {new Date(Date.parse(transfer.answeredAt) + reviewDelay).toLocaleDateString(lang)}.</p>}
      {(due || review) && <><h3>{tr('Reto de repaso', 'Review challenge')}</h3>
        <p>{tr('Empezás en 0. Aplicás H, medís en la base 0/1 y descartás el resultado. Aplicás otra H y volvés a medir. ¿Qué distribución esperás?', 'Start in 0. Apply H, measure in the 0/1 basis and discard the result. Apply H again and measure. What distribution do you expect?')}</p>
        {!review?.correct && options(outcomes, i => {
          if (!get('first-review')) save('first-review', i, i === 1);
          save('review', i, i === 1);
        })}
        {review && <p>{review.correct ? tr('Correcto. La medición intermedia deja 0 o 1. Desde cualquiera de esos estados, H produce un reparto 50/50.', 'Correct. The intermediate measurement leaves 0 or 1. From either state H gives a 50/50 split.') : tr('Seguí por separado cada resultado de la medición intermedia. ¿Qué hace H a cada uno?', 'Follow each intermediate measurement result separately. What does H do to each?')}</p>}
      </>}
    </>}
    </div>
    <button type="button" className="btn-secondary" onClick={onContinue}>{tr('Abrir la lección completa', 'Open full lesson')}</button>
  </section>;
}
