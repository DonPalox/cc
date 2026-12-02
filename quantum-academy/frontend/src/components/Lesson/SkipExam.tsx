import { useEffect, useState } from 'react';
import { api } from '../../api/client';
import { useLanguage } from '../../i18n/LanguageContext';
import type { BiText, SkipQuestion } from '../../types';
import { deterministicShuffle } from '../../utils/pedagogyStore';
import { RichText } from '../Math/MathBlock';


export function SkipExam({ id, title, remaining, onStudy, onBack, onPass }: {
  id: string; title: BiText; remaining: number;
  onStudy: () => void; onBack: () => void; onPass: () => Promise<void>;
}) {
  const {lang, pick} = useLanguage();
  const tr = (es: string, en: string) => lang === 'es' ? es : en;
  const [questions, setQuestions] = useState<SkipQuestion[]>([]);
  const [answers, setAnswers] = useState<Record<string, number>>({});
  const [result, setResult] = useState('');
  const [busy, setBusy] = useState(false);
  const [attempt, setAttempt] = useState(0);
  useEffect(() => {
    const controller = new AbortController();
    api.skipExam(id, controller.signal).then(r => setQuestions(r.questions)).catch(e => {
      if (!controller.signal.aborted) setResult(String(e));
    });
    return () => controller.abort();
  }, [id, attempt]);
  const field = (key: string, prompt: BiText, options: BiText[]) => (
    <fieldset style={{marginBlock: '0.75rem'}}>
      <legend><RichText text={pick(prompt)} inline /></legend>
      {deterministicShuffle(options, key + attempt).map(({item, origIdx}) => (
        <label key={origIdx} className="quiz-option"><input type="radio" name={key}
          checked={answers[key] === origIdx} onChange={() => setAnswers(prev => ({...prev, [key]:origIdx}))} />
          <RichText text={pick(item)} inline /></label>
      ))}
    </fieldset>
  );
  const ready = questions.length > 0 && questions.every(q => answers[q.id] !== undefined &&
    (!q.tier2_options?.length || answers[q.id + ':reason'] !== undefined));
  async function submit() {
    setBusy(true);
    try {
      const r = await api.gradeSkipExam(id, answers);
      if (r.passed) { await onPass(); }
      else {
        setResult(tr(`Acertaste ${r.correct} de ${r.total}. Podés estudiar esta lección o volver a intentarlo.`,
          `You answered ${r.correct} of ${r.total} correctly. Study the lesson or try again.`));
        setAnswers({});
        setAttempt(n => n + 1);
      }
    } catch (e) { setResult(String(e)); }
    finally { setBusy(false); }
  }
  return <section className="card-panel">
    <h1>{tr('Examen para saltear una lección', 'Test out of a lesson')}</h1>
    <h2>{pick(title)}</h2>
    {remaining > 0 && <p>{tr(`Lecciones previas pendientes: ${remaining}.`, `Outstanding prerequisite lessons: ${remaining}.`)}</p>}
    <p>{tr('Para acreditar este tema, acertá todas las preguntas y sus justificaciones. También podés cursar la lección.', 'Answer every question and its reasoning correctly to earn credit, or study the lesson.')}</p>
    {questions.map((q,i) => <div key={q.id}><strong>{tr('Pregunta', 'Question')} {i+1}/{questions.length}</strong>
      {field(q.id,q.prompt,q.options)}
      {q.tier2_prompt && q.tier2_options?.length && field(q.id+':reason',q.tier2_prompt,q.tier2_options)}
    </div>)}
    <p role="status">{result}</p>
    <div className="hero-actions">
      <button className="btn-primary" disabled={!ready || busy} onClick={submit}>{tr('Corregir examen','Grade exam')}</button>
      {result && !questions.length && <button className="btn-secondary" onClick={() => setAttempt(n=>n+1)}>{tr('Reintentar','Retry')}</button>}
      <button className="btn-secondary" onClick={onStudy}>{tr('Estudiar esta lección','Study this lesson')}</button>
      <button className="btn-secondary" onClick={onBack}>{tr('Volver al mapa','Back to map')}</button>
    </div>
  </section>;
}
