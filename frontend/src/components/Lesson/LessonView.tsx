import { SkipExam } from './SkipExam';
import { InterferencePilot } from './InterferencePilot';
import { pilotLesson } from './interferenceSchedule';
import React, { Suspense, useEffect, useMemo, useRef, useState } from 'react';
import {
  AlertTriangle,
  ArrowLeft,
  ArrowRight,
  Check,
  CheckCircle2,
  ChevronDown,
  ChevronUp,
  Code2,
  Copy,
  ExternalLink,
  FlaskConical,
  Play,
  Radio,
  Save,
} from 'lucide-react';
import { api } from '../../api/client';
import { useLanguage } from '../../i18n/LanguageContext';
import type {
  BiText,
  CodingChallenge,
  LessonDetail,
  LessonSummary,
  MicroLesson,
  NumericQuestion,
  ProgressSummary,
  QuizQuestion,
  RadarItem,
  TrackSummary,
} from '../../types';
import {
  MISCONCEPTION_CATALOG,
  computeLessonMastery,
  deterministicShuffle,
  usePedagogyState,
} from '../../utils/pedagogyStore';
import { MathBlock, RichText } from '../Math/MathBlock';
import { MicroLessonCard } from '../Radar/MicroLessonCard';
import { LabMissionsPanel, type LiveLabState } from '../Visualizers/LabMissionsPanel';

const GraderWorkspace = React.lazy(() =>
  import('../Practice/GraderWorkspace').then((m) => ({ default: m.GraderWorkspace })),
);
const ParsonsWorkspace = React.lazy(() =>
  import('../Practice/ParsonsWorkspace').then((m) => ({ default: m.ParsonsWorkspace })),
);
const BB84Visualizer = React.lazy(() =>
  import('../Visualizers/BB84Visualizer').then((m) => ({ default: m.BB84Visualizer })),
);
const BlochSphere3D = React.lazy(() =>
  import('../Visualizers/BlochSphere3D').then((m) => ({ default: m.BlochSphere3D })),
);
const CircuitStudio = React.lazy(() =>
  import('../Visualizers/CircuitStudio').then((m) => ({ default: m.CircuitStudio })),
);
const CodeSandbox = React.lazy(() =>
  import('../Visualizers/CodeSandbox').then((m) => ({ default: m.CodeSandbox })),
);
const HardwareTable = React.lazy(() =>
  import('../Visualizers/HardwareTable').then((m) => ({ default: m.HardwareTable })),
);
const LinearAlgebraLab = React.lazy(() =>
  import('../Visualizers/LinearAlgebraLab').then((m) => ({ default: m.LinearAlgebraLab })),
);
const SurfaceCodeLab = React.lazy(() =>
  import('../Visualizers/SurfaceCodeLab').then((m) => ({ default: m.SurfaceCodeLab })),
);
const VariationalLandscapeLab = React.lazy(() =>
  import('../Visualizers/VariationalLandscapeLab').then((m) => ({
    default: m.VariationalLandscapeLab,
  })),
);

interface LessonViewProps {
  lessonId: string;
  progress: ProgressSummary | null;
  tracks?: TrackSummary[];
  userId?: number | string;
  offlineMode?: boolean;
  onBack: () => void;
  onProgressUpdated: () => void;
  onSelectLesson: (id: string) => void;
  onOpenChallengeInPractice?: (challengeId: string) => void;
  onOpenCodeInSandbox?: (code: string, sourceTitle: string) => void;
}

type LessonTab = 'theory' | 'lab' | 'quiz' | 'notes';

function interpolateTemplate(text: string, params: Record<string, number | string>): string {
  let out = text.replace(/\{\{/g, '{').replace(/\}\}/g, '}');
  for (const [k, v] of Object.entries(params)) {
    out = out.replaceAll(`{${k}}`, String(v));
  }
  return out;
}

function resolveNumericInstance(
  nq: NumericQuestion,
  seed: number,
): {
  prompt: BiText;
  expected: number;
  formulaHint: BiText | null;
  explanation: BiText;
} {
  const variants = nq.variants ?? [];
  if (variants.length === 0) {
    return {
      prompt: nq.prompt,
      expected: nq.numeric_answer,
      formulaHint: nq.formula_hint ?? null,
      explanation: nq.explanation,
    };
  }
  const idx = ((seed % variants.length) + variants.length) % variants.length;
  const chosen = variants[idx];
  const params = chosen.params ?? {};
  const expl = chosen.explanation ?? nq.explanation;
  return {
    prompt: {
      es: interpolateTemplate(nq.prompt.es, params),
      en: interpolateTemplate(nq.prompt.en, params),
    },
    expected: chosen.numeric_answer,
    formulaHint: nq.formula_hint
      ? {
          es: interpolateTemplate(nq.formula_hint.es, params),
          en: interpolateTemplate(nq.formula_hint.en, params),
        }
      : null,
    explanation: {
      es: interpolateTemplate(expl.es, params),
      en: interpolateTemplate(expl.en, params),
    },
  };
}

export const LessonView: React.FC<LessonViewProps> = ({
  lessonId,
  progress,
  tracks = [],
  userId,
  offlineMode = false,
  onBack,
  onProgressUpdated,
  onSelectLesson,
  onOpenChallengeInPractice,
  onOpenCodeInSandbox,
}) => {
  const { lang, pick, t } = useLanguage();
  const {
    state: pedagogy,
    recordCheckpoint,
    recordMisconception,
    recordNumericAttempt,
  } = usePedagogyState(userId);

  const [lesson, setLesson] = useState<LessonDetail | null>(null);
  const [lessonError, setLessonError] = useState<string | null>(null);
  const [relatedRadar, setRelatedRadar] = useState<RadarItem[]>([]);
  const [relatedMicro, setRelatedMicro] = useState<MicroLesson[]>([]);
  const [linkedChallenges, setLinkedChallenges] = useState<CodingChallenge[]>([]);
  const [activeTab, setActiveTab] = useState<LessonTab>('theory');
  const [testingOut, setTestingOut] = useState(false);
  const [fullPilotLesson, setFullPilotLesson] = useState(false);
  const [labVisited, setLabVisited] = useState<boolean>(false);
  const [copiedIdx, setCopiedIdx] = useState<number | null>(null);
  const [showInlineLab, setShowInlineLab] = useState<boolean>(false);
  const [liveLabState, setLiveLabState] = useState<LiveLabState>({});

  const [answers, setAnswers] = useState<Record<string, number>>({});
  const [tier2Answers, setTier2Answers] = useState<Record<string, number>>({});
  const [quizSubmitted, setQuizSubmitted] = useState<boolean>(false);
  const [quizScore, setQuizScore] = useState<number | null>(null);
  const [quizRetrySeed, setQuizRetrySeed] = useState<number>(0);
  const [reviewMistakesOnly, setReviewMistakesOnly] = useState<boolean>(false);
  const [checkpointAnswers, setCheckpointAnswers] = useState<Record<string, number>>({});
  const [checkpointChecked, setCheckpointChecked] = useState<Record<string, boolean>>({});
  const [numericInputs, setNumericInputs] = useState<Record<string, string>>({});
  const [numericFeedback, setNumericFeedback] = useState<
    Record<string, { checked: boolean; correct: boolean; expected: number; explanation: BiText }>
  >({});
  const [numericSeeds, setNumericSeeds] = useState<Record<string, number>>({});
  const [selectedChallengeIdx, setSelectedChallengeIdx] = useState<number>(0);

  const [noteText, setNoteText] = useState<string>('');
  const [noteStatus, setNoteStatus] = useState<string>('');
  const [actionError, setActionError] = useState<string | null>(null);
  const activeLessonIdRef = useRef<string>(lessonId);
  activeLessonIdRef.current = lessonId;

  useEffect(() => {
    setFullPilotLesson(false);
    setCheckpointAnswers({});
    setCheckpointChecked({});
  }, [lessonId, userId]);

  useEffect(() => {
    let cancelled = false;
    const controller = new AbortController();
    setLesson(null);
    setLiveLabState({});
    setLinkedChallenges([]);
    setActionError(null);
    setActiveTab('theory');
    setLabVisited(false);
    setLessonError(null);
    setAnswers({});
    setTier2Answers({});
    setQuizSubmitted(false);
    setQuizScore(null);
    setReviewMistakesOnly(false);
    setNumericInputs({});
    setNumericFeedback({});
    setNumericSeeds({});
    setSelectedChallengeIdx(0);
    setNoteStatus('');
    setShowInlineLab(false);

    api
      .getLesson(lessonId, controller.signal)
      .then((res) => {
        if (cancelled) return;
        setLesson(res.lesson);
        setRelatedRadar(res.related_radar);
        setRelatedMicro(res.related_micro_lessons);
      })
      .catch((err) => {
        if (cancelled || (err as { name?: string })?.name === 'AbortError') return;
        setLesson(null);
        setLessonError(err instanceof Error ? err.message : String(err));
      });
    api
      .getChallenges({ lesson_id: lessonId }, controller.signal)
      .then((res) => {
        if (cancelled) return;
        setLinkedChallenges(res.challenges);
      })
      .catch((err) => {
        if (cancelled || (err as { name?: string })?.name === 'AbortError') return;
        setLinkedChallenges([]);
      });
    return () => {
      cancelled = true;
      controller.abort();
    };
  }, [lessonId]);

  useEffect(() => {
    if (activeTab === 'lab') {
      setLabVisited(true);
      setShowInlineLab(false);
    }
  }, [activeTab]);

  // Restore saved checkpoints from pedagogyStore
  useEffect(() => {
    if (!lesson) return;
    const savedAns: Record<string, number> = {};
    const savedChk: Record<string, boolean> = {};
    for (const sec of lesson.sections) {
      const cp = sec.checkpoint;
      if (!cp) continue;
      const rec = pedagogy.checkpoints[`${lesson.id}:${cp.id}`];
      if (rec) {
        savedAns[cp.id] = rec.selectedOrigIdx;
        savedChk[cp.id] = true;
      }
    }
    setCheckpointAnswers((prev) => ({ ...prev, ...savedAns }));
    setCheckpointChecked((prev) => ({ ...prev, ...savedChk }));
  }, [lesson, pedagogy.checkpoints, userId]);

  const existingNoteContent = useMemo(
    () => progress?.notes.find((n) => n.lesson_id === lessonId)?.content ?? '',
    [lessonId, progress?.notes],
  );

  useEffect(() => {
    setNoteText(existingNoteContent);
  }, [lessonId, existingNoteContent]);

  const flatLessons: LessonSummary[] = useMemo(
    () => tracks.flatMap((tr) => tr.lessons),
    [tracks],
  );

  const lessonById = useMemo(() => {
    const map = new Map<string, LessonSummary>();
    for (const l of flatLessons) map.set(l.id, l);
    return map;
  }, [flatLessons]);

  const completedSet = useMemo(() => {
    const set = new Set<string>();
    for (const p of progress?.lessons ?? []) {
      if (p.completed) set.add(p.lesson_id);
    }
    return set;
  }, [progress]);

  if (lessonError) {
    return (
      <div className="card-panel" role="alert">
        <p style={{ color: 'var(--rose)', fontWeight: 600, marginTop: 0 }}>
          {lang === 'es'
            ? `No se pudo cargar la lección: ${lessonError}`
            : `Could not load lesson: ${lessonError}`}
        </p>
        <button type="button" className="btn-secondary" onClick={onBack}>
          <ArrowLeft size={15} />
          {t('backToRoadmap')}
        </button>
      </div>
    );
  }

  if (!lesson || lesson.id !== lessonId || (!progress && !offlineMode) || !tracks.length) {
    return (
      <div className="card-panel">
        <p style={{ color: 'var(--text-muted)' }}>
          {lang === 'es' ? 'Cargando lección...' : 'Loading lesson...'}
        </p>
      </div>
    );
  }

  const progRecord = progress?.lessons.find((p) => p.lesson_id === lesson.id);
  const isCompleted = Boolean(progRecord?.completed);
  const mastery = computeLessonMastery(
    lesson.id,
    progRecord,
    linkedChallenges,
    pedagogy,
    lesson,
  );

  const curIdx = flatLessons.findIndex((l) => l.id === lesson.id);
  const prevLesson = curIdx > 0 ? flatLessons[curIdx - 1] : null;
  const nextLesson =
    curIdx >= 0 && curIdx < flatLessons.length - 1 ? flatLessons[curIdx + 1] : null;

  const pending: LessonSummary[] = [];
  const visited = new Set<string>();
  function collectPrerequisites(item: LessonSummary) {
    for (const id of item.prerequisites) {
      if (completedSet.has(id) || visited.has(id)) continue;
      visited.add(id);
      const prerequisite = lessonById.get(id);
      if (prerequisite) {
        collectPrerequisites(prerequisite);
        pending.push(prerequisite);
      }
    }
  }
  if (!isCompleted) collectPrerequisites(lesson);
  const studied = mastery.checkpointsTotal > 0 &&
    mastery.checkpointsDone === mastery.checkpointsTotal && mastery.labMissionDone;

  const missingPrereqs = lesson.prerequisites.filter((pid) => !completedSet.has(pid));

  const isQuizQuestionCorrect = (q: QuizQuestion): boolean => {
    const tier1Ok = answers[q.id] === q.correct_index;
    const hasTier2 = Boolean(q.tier2_prompt && q.tier2_options?.length);
    const tier2Ok = !hasTier2 || tier2Answers[q.id] === (q.tier2_correct_index ?? 0);
    return tier1Ok && tier2Ok;
  };

  const toggleCompletion = async () => {
    try {
      setActionError(null);
      await api.updateLessonProgress(lesson.id, { completed: !isCompleted });
      onProgressUpdated();
    } catch (err) {
      setActionError(err instanceof Error ? err.message : String(err));
    }
  };

  const handleGradeQuiz = async () => {
    const total = lesson.quiz.length;
    let correct = 0;
    for (const q of lesson.quiz) {
      const ok = isQuizQuestionCorrect(q);
      if (ok) correct += 1;
      if (q.misconception_tag) {
        recordMisconception(q.misconception_tag, lesson.id, ok);
      }
    }
    const pct = total > 0 ? Math.round((correct / total) * 100) : 0;
    setQuizScore(pct);
    setQuizSubmitted(true);
    try {
      setActionError(null);
      await api.updateLessonProgress(lesson.id, {
        quiz_score: pct,
        completed: pct >= 70 ? true : undefined,
      });
      onProgressUpdated();
    } catch (err) {
      setActionError(err instanceof Error ? err.message : String(err));
    }
  };

  const handleSaveNote = async () => {
    try {
      setActionError(null);
      await api.updateLessonNote(lesson.id, noteText);
      setNoteStatus(t('savedSuccess'));
      onProgressUpdated();
    } catch (err) {
      setActionError(err instanceof Error ? err.message : String(err));
    }
  };

  const tabOrder: LessonTab[] = ['theory', 'lab', 'quiz', 'notes'];
  const handleTabKeyDown = (e: React.KeyboardEvent, idx: number) => {
    let nextIdx: number;
    if (e.key === 'ArrowRight') nextIdx = (idx + 1) % tabOrder.length;
    else if (e.key === 'ArrowLeft') nextIdx = (idx - 1 + tabOrder.length) % tabOrder.length;
    else if (e.key === 'Home') nextIdx = 0;
    else if (e.key === 'End') nextIdx = tabOrder.length - 1;
    else return;
    e.preventDefault();
    const nextTab = tabOrder[nextIdx];
    setActiveTab(nextTab);
    document.getElementById(`lesson-tab-${nextTab}`)?.focus();
  };

  const renderLabWidget = (compactMode = false) => (
    <Suspense
      fallback={
        <div className="card-panel">
          <p style={{ color: 'var(--text-muted)', margin: 0 }}>
            {lang === 'es' ? 'Cargando laboratorio...' : 'Loading interactive lab...'}
          </p>
        </div>
      }
    >
      {lesson.lab.kind === 'linear_algebra' && (
        <LinearAlgebraLab
          initialPresetId={lesson.lab.preset_id}
          onStateChange={(la) => setLiveLabState((prev) => ({ ...prev, linalg: la }))}
        />
      )}
      {lesson.lab.kind === 'bloch' && (
        <BlochSphere3D
          initialPresetId={lesson.lab.preset_id}
          onStateChange={(b) => setLiveLabState((prev) => ({ ...prev, bloch: b }))}
        />
      )}
      {lesson.lab.kind === 'circuit' && (
        <CircuitStudio
          initialPresetId={lesson.lab.preset_id}
          initialNoiseEnabled={Boolean(lesson.lab.default_noise_enabled)}
          initialResultTab={lesson.lab.default_result_tab}
          compact={compactMode}
          savedCircuits={progress?.circuits}
          onSavedCircuitsChanged={onProgressUpdated}
          onStateChange={(c) => setLiveLabState((prev) => ({ ...prev, circuit: c }))}
        />
      )}
      {lesson.lab.kind === 'sandbox' && (
        <CodeSandbox
          initialTemplateId={lesson.lab.preset_id}
          onStateChange={(sb) => setLiveLabState((prev) => ({ ...prev, sandbox: sb }))}
        />
      )}
      {lesson.lab.kind === 'hardware_compare' && (
        <HardwareTable
          initialFilter={lesson.lab.preset_id}
          onStateChange={(hw) => setLiveLabState((prev) => ({ ...prev, hardware: hw }))}
        />
      )}
      {lesson.lab.kind === 'surface_code' && (
        <SurfaceCodeLab
          initialDistance={lesson.lab.preset_id === 'd5' ? 5 : 3}
          onStateChange={(s) => setLiveLabState((prev) => ({ ...prev, surface: s }))}
        />
      )}
      {lesson.lab.kind === 'bb84' && (
        <BB84Visualizer
          initialEveEnabled={lesson.lab.preset_id !== 'eve_off'}
          onStateChange={(b) => setLiveLabState((prev) => ({ ...prev, bb84: b }))}
        />
      )}
      {lesson.lab.kind === 'variational' && (
        <VariationalLandscapeLab
          initialMode={lesson.lab.preset_id === 'qaoa_k3' ? 'qaoa_k3' : 'vqe_h2'}
          onStateChange={(v) => setLiveLabState((prev) => ({ ...prev, vqe: v }))}
        />
      )}
    </Suspense>
  );

  if (lesson.id === pilotLesson && !fullPilotLesson) {
    return <div>
      <button type="button" className="btn-secondary" onClick={onBack}>
        <ArrowLeft size={15} />{t('backToRoadmap')}
      </button>
      <InterferencePilot key={String(userId)} records={pedagogy.checkpoints}
        record={recordCheckpoint} onContinue={() => setFullPilotLesson(true)} />
    </div>;
  }

  const examLesson = pending[0] ?? (testingOut && !isCompleted ? lesson : null);
  if (examLesson) {
    return <SkipExam key={examLesson.id} id={examLesson.id} title={examLesson.title}
      remaining={pending.length} onBack={onBack}
      onStudy={() => {
        setTestingOut(false);
        if (examLesson.id !== lesson.id) onSelectLesson(examLesson.id);
      }}
      onPass={async () => {
        await onProgressUpdated();
        setTestingOut(false);
      }} />;
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.75rem', alignItems: 'center' }}>
        <button type="button" className="btn-secondary" onClick={onBack}>
          <ArrowLeft size={15} />
          {t('backToRoadmap')}
        </button>

        <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', alignItems: 'center' }}>
          <span
            className={`badge-chip mastery-badge-l${mastery.level}`}
            title={
              lang === 'es'
                ? `Checkpoints: ${mastery.checkpointsDone}/${mastery.checkpointsTotal} · Quiz: ${mastery.quizScore ?? 0}% · Lab POE: ${mastery.labMissionDone ? 'Sí' : 'Pendiente'}`
                : `Checkpoints: ${mastery.checkpointsDone}/${mastery.checkpointsTotal} · Quiz: ${mastery.quizScore ?? 0}% · POE Lab: ${mastery.labMissionDone ? 'Yes' : 'Pending'}`
            }
          >
            {lang === 'es' ? mastery.labelEs : mastery.labelEn}
          </span>
          <button
            type="button"
            className={isCompleted ? 'btn-secondary' : 'btn-primary'}
            onClick={isCompleted || studied ? toggleCompletion : () => setTestingOut(true)}
          >
            <CheckCircle2 size={15} />
            {isCompleted ? t('completedBadge') + ' · ' + t('markIncomplete') :
              studied ? t('markComplete') : (lang === 'es' ? 'Saltear con examen' : 'Test out of lesson')}
          </button>
        </div>
      </div>

      {actionError && (
        <div className="card-panel" role="alert" style={{ color: 'var(--rose)', padding: '0.75rem 1rem' }}>
          {actionError}
        </div>
      )}

      <header className="card-panel">
        <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', marginBottom: '0.6rem', alignItems: 'center' }}>
          <span className="badge-chip">{lesson.track_id}</span>
          <span className="mini-tag">{lesson.difficulty}</span>
          <span className="mini-tag">
            {lesson.estimated_minutes} {t('minRead')}
          </span>
          <span className="mini-tag" style={{ fontFamily: 'var(--font-mono)' }}>
            Checkpoints: {mastery.checkpointsDone}/{mastery.checkpointsTotal}
          </span>
          {progRecord && progRecord.best_quiz_score > 0 && (
            <span className="impact-pill">
              Best Quiz: {progRecord.best_quiz_score}%
            </span>
          )}
          {relatedRadar.some((r) => r.source_type === 'release' || r.impact_score >= 88) && (
            <button
              type="button"
              className="mini-tag"
              style={{
                borderColor: 'var(--amber)',
                color: 'var(--amber)',
                fontWeight: 700,
                display: 'inline-flex',
                alignItems: 'center',
                gap: '0.3rem',
              }}
              onClick={() => setActiveTab('notes')}
            >
              <Radio size={12} />
              {lang === 'es' ? 'Actualización de Frontera' : 'Frontier Update'} ({relatedRadar.length})
            </button>
          )}
        </div>

        <h1 style={{ fontSize: 'clamp(1.4rem, 2.5vw, 2rem)', marginBottom: '0.5rem' }}>
          {pick(lesson.title)}
        </h1>
        <p style={{ margin: 0, color: 'var(--text-muted)' }}>{pick(lesson.summary)}</p>

        {lesson.prerequisites.length > 0 && (
          <div style={{ marginTop: '0.85rem', display: 'flex', flexDirection: 'column', gap: '0.45rem' }}>
            <div style={{ display: 'flex', gap: '0.45rem', flexWrap: 'wrap', alignItems: 'center', fontSize: '0.82rem' }}>
              <span style={{ color: 'var(--text-muted)' }}>
                {lang === 'es' ? 'Prerrequisitos:' : 'Prerequisites:'}
              </span>
              {lesson.prerequisites.map((preId) => {
                const preLesson = lessonById.get(preId);
                const done = completedSet.has(preId);
                return (
                  <button
                    key={preId}
                    type="button"
                    className="mini-tag"
                    style={{
                      borderColor: done ? 'var(--emerald)' : 'var(--amber)',
                      color: done ? 'var(--emerald)' : undefined,
                    }}
                    onClick={() => onSelectLesson(preId)}
                  >
                    {done ? '✓ ' : '• '}
                    {preLesson ? pick(preLesson.title) : preId}
                  </button>
                );
              })}
            </div>
            {missingPrereqs.length > 0 && (
              <div
                style={{
                  fontSize: '0.8rem',
                  color: 'var(--amber)',
                  display: 'flex',
                  alignItems: 'center',
                  gap: '0.4rem',
                }}
              >
                <AlertTriangle size={14} />
                <span>
                  {lang === 'es'
                    ? 'Recomendación pedagógica: tienes prerrequisitos pendientes arriba; puedes explorarlos con un clic si algún concepto resulta nuevo.'
                    : 'Pedagogical tip: you have pending prerequisites above; click any chip to review them if a concept feels unfamiliar.'}
                </span>
              </div>
            )}
          </div>
        )}
      </header>

      <div className="tabs-container">
        <div role="tablist" aria-label={pick(lesson.title)}>
          {[
            { id: 'theory', label: t('tabTheory') },
            { id: 'lab', label: t('tabLab') },
            { id: 'quiz', label: `${t('tabQuiz')} (${lesson.quiz.length})` },
            { id: 'notes', label: `${t('tabNotesRadar')} (${relatedRadar.length})` },
          ].map((tb, idx) => (
            <button
              key={tb.id}
              id={`lesson-tab-${tb.id}`}
              type="button"
              role="tab"
              aria-selected={activeTab === tb.id}
              onClick={() => setActiveTab(tb.id as LessonTab)}
              onKeyDown={(e) => handleTabKeyDown(e, idx)}
            >
              {tb.label}
            </button>
          ))}
        </div>

        <div role="tabpanel" aria-labelledby="lesson-tab-theory" hidden={activeTab !== 'theory'} tabIndex={activeTab === 'theory' ? 0 : undefined}>
          <div className="tab-panel-body">
            {/* Inline Collapsible Live Lab Bar inside Theory Tab */}
            <div
              className="card-panel"
              style={{
                marginBottom: '1.25rem',
                background: 'color-mix(in srgb, var(--accent) 6%, var(--surface-alt))',
                borderColor: 'color-mix(in srgb, var(--accent) 35%, var(--border))',
              }}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.6rem' }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                  <FlaskConical size={17} color="var(--accent)" />
                  <div>
                    <strong style={{ fontSize: '0.92rem' }}>{pick(lesson.lab.title)}</strong>
                    <div style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>
                      {lang === 'es'
                        ? 'Experimenta con el simulador aquí mismo mientras lees la teoría y las ecuaciones'
                        : 'Experiment with the interactive simulator right here while reading the theory & equations'}
                    </div>
                  </div>
                </div>
                <div style={{ display: 'flex', gap: '0.45rem' }}>
                  <button
                    type="button"
                    className="btn-primary"
                    style={{ fontSize: '0.82rem', padding: '0.4rem 0.85rem' }}
                    onClick={() => setShowInlineLab((v) => !v)}
                  >
                    {showInlineLab ? <ChevronUp size={15} /> : <ChevronDown size={15} />}
                    {showInlineLab
                      ? lang === 'es'
                        ? 'Ocultar Lab en Teoría'
                        : 'Collapse Inline Lab'
                      : lang === 'es'
                        ? 'Abrir Lab Interactivo Aquí'
                        : 'Open Interactive Lab Here'}
                  </button>
                  <button
                    type="button"
                    className="btn-secondary"
                    style={{ fontSize: '0.82rem', padding: '0.4rem 0.75rem' }}
                    onClick={() => setActiveTab('lab')}
                  >
                    {t('tabLab')} →
                  </button>
                </div>
              </div>

              {activeTab === 'theory' && showInlineLab && (
                <div style={{ marginTop: '1rem', paddingTop: '1rem', borderTop: '1px solid var(--border)' }}>
                  <LabMissionsPanel
                    lessonId={lesson.id}
                    missions={lesson.lab.missions ?? []}
                    liveState={liveLabState}
                    userId={userId}
                  />
                  {renderLabWidget(true)}
                </div>
              )}
            </div>

            <section style={{ marginBottom: '1.25rem' }}>
              <h2 style={{ fontSize: '1.08rem', marginBottom: '0.5rem' }}>{t('learningObjectives')}</h2>
              <ul style={{ margin: 0, paddingLeft: '1.3rem' }}>
                {lesson.learning_objectives.map((obj, idx) => (
                  <li key={idx} style={{ marginBottom: '0.3rem' }}>
                    <RichText text={pick(obj)} inline />
                  </li>
                ))}
              </ul>
            </section>

            {lesson.sections.map((sec, idx) => (
              <section key={idx} style={{ marginTop: '1.5rem' }}>
                <h3 style={{ fontSize: '1.15rem', marginBottom: '0.45rem' }}>{pick(sec.title)}</h3>
                <RichText text={pick(sec.body)} />
                {sec.equations.map((eq, eqIdx) => (
                  <MathBlock key={eqIdx} tex={eq} />
                ))}
                {sec.code_example && (
                  <div style={{ margin: '0.75rem 0' }}>
                    <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '0.45rem', marginBottom: '0.35rem', flexWrap: 'wrap' }}>
                      <button
                        type="button"
                        className="icon-btn"
                        style={{ fontSize: '0.78rem', padding: '0.3rem 0.6rem' }}
                        onClick={() => {
                          navigator.clipboard?.writeText(sec.code_example || '');
                          setCopiedIdx(idx);
                          setTimeout(() => setCopiedIdx(null), 1600);
                        }}
                      >
                        {copiedIdx === idx ? <Check size={13} /> : <Copy size={13} />}
                        {copiedIdx === idx ? t('copiedBtn') : t('copyCodeBtn')}
                      </button>
                      {onOpenCodeInSandbox && (
                        <button
                          type="button"
                          className="btn-secondary"
                          style={{ fontSize: '0.78rem', padding: '0.3rem 0.65rem' }}
                          onClick={() => onOpenCodeInSandbox(sec.code_example!, pick(lesson.title))}
                        >
                          <Play size={13} />
                          {t('openInSandboxBtn')}
                        </button>
                      )}
                    </div>
                    <pre className="code-block" style={{ margin: 0 }}>{sec.code_example}</pre>
                  </div>
                )}
                {sec.callout && (
                  <div className="callout-box">
                    <RichText text={pick(sec.callout)} />
                  </div>
                )}
                {sec.derivation && (
                  <details className="derivation-box">
                    <summary className="derivation-summary">
                      <span style={{ display: 'inline-flex', alignItems: 'center', gap: '0.5rem' }}>
                        <span className="badge-chip">§ {lang === 'es' ? 'Demostración Formal' : 'Formal Proof'}</span>
                        <span>{pick(sec.derivation.title)}</span>
                      </span>
                      <span style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>
                        {lang === 'es' ? 'Expandir derivación ▾' : 'Expand derivation ▾'}
                      </span>
                    </summary>
                    <div className="derivation-body">
                      {sec.derivation.summary && (
                        <p style={{ margin: 0, color: 'var(--text-muted)', fontSize: '0.92rem' }}>
                          <RichText text={pick(sec.derivation.summary)} inline />
                        </p>
                      )}
                      <div className="step-list">
                        {sec.derivation.steps.map((st, sIdx) => (
                          <div key={sIdx} className="step-item">
                            <div style={{ fontWeight: 700, fontSize: '0.9rem', marginBottom: '0.25rem' }}>
                              {pick(st.label)}
                            </div>
                            <div style={{ fontSize: '0.9rem' }}>
                              <RichText text={pick(st.explanation)} inline />
                            </div>
                            {st.equation && <MathBlock tex={st.equation} />}
                          </div>
                        ))}
                      </div>
                      {sec.derivation.takeaway && (
                        <div className="callout-box" style={{ margin: 0 }}>
                          <RichText text={pick(sec.derivation.takeaway)} inline />
                        </div>
                      )}
                    </div>
                  </details>
                )}
                {sec.worked_example && (
                  <div className="worked-example-box">
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: '0.5rem', flexWrap: 'wrap' }}>
                      <strong style={{ fontSize: '1.02rem' }}>{pick(sec.worked_example.title)}</strong>
                      <span className="badge-chip">
                        {lang === 'es' ? 'Ejemplo Resuelto' : 'Worked Example'}
                      </span>
                    </div>
                    <div style={{ fontSize: '0.94rem' }}>
                      <RichText text={pick(sec.worked_example.problem)} />
                    </div>
                    <div className="step-list">
                      {sec.worked_example.steps.map((st, sIdx) => (
                        <div key={sIdx} className="step-item">
                          <div style={{ fontWeight: 700, fontSize: '0.88rem', marginBottom: '0.25rem' }}>
                            {pick(st.label)}
                          </div>
                          <div style={{ fontSize: '0.9rem' }}>
                            <RichText text={pick(st.explanation)} inline />
                          </div>
                          {st.equation && <MathBlock tex={st.equation} />}
                        </div>
                      ))}
                    </div>
                    <div className="callout-box" style={{ margin: 0, borderLeftColor: 'var(--success)' }}>
                      <strong>{lang === 'es' ? 'Conclusión: ' : 'Result: '}</strong>
                      <RichText text={pick(sec.worked_example.result)} inline />
                    </div>
                    {sec.worked_example.verification_code && (
                      <div>
                        <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '0.45rem', marginBottom: '0.35rem', flexWrap: 'wrap' }}>
                          <button
                            type="button"
                            className="icon-btn"
                            style={{ fontSize: '0.78rem', padding: '0.3rem 0.6rem' }}
                            onClick={() => {
                              navigator.clipboard?.writeText(sec.worked_example?.verification_code || '');
                              setCopiedIdx(idx + 1000);
                              setTimeout(() => setCopiedIdx(null), 1600);
                            }}
                          >
                            {copiedIdx === idx + 1000 ? <Check size={13} /> : <Copy size={13} />}
                            {copiedIdx === idx + 1000 ? t('copiedBtn') : t('copyCodeBtn')}
                          </button>
                          {onOpenCodeInSandbox && (
                            <button
                              type="button"
                              className="btn-secondary"
                              style={{ fontSize: '0.78rem', padding: '0.3rem 0.65rem' }}
                              onClick={() =>
                                onOpenCodeInSandbox(
                                  sec.worked_example!.verification_code!,
                                  pick(sec.worked_example!.title),
                                )
                              }
                            >
                              <Play size={13} />
                              {t('openInSandboxBtn')}
                            </button>
                          )}
                        </div>
                        <pre className="code-block" style={{ margin: 0 }}>
                          {sec.worked_example.verification_code}
                        </pre>
                      </div>
                    )}
                  </div>
                )}
                {sec.checkpoint && (() => {
                  const cp = sec.checkpoint;
                  const cpChosen = checkpointAnswers[cp.id];
                  const cpDone = Boolean(checkpointChecked[cp.id]);
                  const cpIsCorrect = cpChosen === cp.correct_index;
                  const shuffledCpOpts = deterministicShuffle(
                    cp.options,
                    `cp:${lesson.id}:${cp.id}`,
                  );
                  return (
                    <div
                      className="card-panel"
                      style={{
                        marginTop: '0.85rem',
                        borderLeft: '3px solid var(--accent)',
                        background: 'var(--surface-alt)',
                      }}
                    >
                      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: '0.5rem', flexWrap: 'wrap', marginBottom: '0.5rem' }}>
                        <span className="badge-chip">{t('checkpointBadge')}</span>
                        {cpDone && (
                          <span
                            className="mini-tag"
                            style={{
                              borderColor: cpIsCorrect ? 'var(--emerald)' : 'var(--rose)',
                              color: cpIsCorrect ? 'var(--emerald)' : 'var(--rose)',
                              fontWeight: 700,
                            }}
                          >
                            {cpIsCorrect ? t('checkpointCorrect') : t('checkpointIncorrect')}
                          </span>
                        )}
                      </div>
                      <div style={{ fontWeight: 700, marginBottom: '0.55rem' }}>
                        <RichText text={pick(cp.prompt)} inline />
                      </div>
                      {shuffledCpOpts.map(({ item: opt, origIdx }) => {
                        const chosen = cpChosen === origIdx;
                        const isRight = origIdx === cp.correct_index;
                        let borderColor = 'var(--border)';
                        if (cpDone) {
                          if (isRight) borderColor = 'var(--emerald)';
                          else if (chosen) borderColor = 'var(--rose)';
                        }
                        return (
                          <label key={origIdx} className="quiz-option" style={{ borderColor }}>
                            <input
                              type="radio"
                              name={`cp-${cp.id}`}
                              checked={chosen}
                              onChange={() => {
                                setCheckpointAnswers((prev) => ({ ...prev, [cp.id]: origIdx }));
                                setCheckpointChecked((prev) => ({ ...prev, [cp.id]: false }));
                              }}
                            />
                            <RichText text={pick(opt)} inline />
                          </label>
                        );
                      })}
                      <div style={{ marginTop: '0.55rem' }}>
                        <button
                          type="button"
                          className="btn-secondary"
                          disabled={cpChosen === undefined}
                          onClick={() => {
                            if (cpChosen === undefined) return;
                            const ok = cpChosen === cp.correct_index;
                            setCheckpointChecked((prev) => ({ ...prev, [cp.id]: true }));
                            recordCheckpoint(lesson.id, cp.id, cpChosen, ok);
                            if (cp.misconception_tag) {
                              recordMisconception(cp.misconception_tag, lesson.id, ok);
                            }
                          }}
                        >
                          {t('checkpointCheckBtn')}
                        </button>
                      </div>
                      {cpDone && (
                        <div className="callout-box" style={{ marginTop: '0.6rem', marginBottom: 0 }}>
                          <RichText text={pick(cp.explanation)} inline />
                        </div>
                      )}
                    </div>
                  );
                })()}
              </section>
            ))}

            <section style={{ marginTop: '2rem', paddingTop: '1rem', borderTop: '1px solid var(--border)' }}>
              <h3 style={{ fontSize: '1rem', marginBottom: '0.5rem' }}>{t('referencesTitle')}</h3>
              <ul style={{ margin: 0, paddingLeft: '1.25rem' }}>
                {lesson.references.map((ref, rIdx) => (
                  <li key={rIdx} style={{ marginBottom: '0.35rem', fontSize: '0.9rem' }}>
                    <a href={ref.url} target="_blank" rel="noreferrer">
                      {ref.title} <ExternalLink size={12} style={{ verticalAlign: 'middle' }} />
                    </a>{' '}
                    · <span style={{ color: 'var(--text-muted)' }}>{ref.authors_or_org} ({ref.year})</span>
                  </li>
                ))}
              </ul>
            </section>
          </div>
        </div>

        <div role="tabpanel" aria-labelledby="lesson-tab-lab" hidden={activeTab !== 'lab'}>
          {(activeTab === 'lab' || (labVisited && !showInlineLab)) && (
            <div className="tab-panel-body">
              <div className="callout-box" style={{ marginTop: 0 }}>
                <strong>{pick(lesson.lab.title)}</strong>
                <p style={{ margin: '0.35rem 0 0', fontSize: '0.92rem' }}>
                  <RichText text={pick(lesson.lab.instructions)} inline />
                </p>
              </div>

              <LabMissionsPanel
                lessonId={lesson.id}
                missions={lesson.lab.missions ?? []}
                liveState={liveLabState}
                userId={userId}
              />

              {renderLabWidget(false)}

              <Suspense fallback={null}>
                <div style={{ marginTop: '1.5rem' }}>
                  <ParsonsWorkspace lessonIdFilter={lesson.id} userId={userId} />
                </div>

                {linkedChallenges.length > 0 && (() => {
                  const activeChallenge = linkedChallenges[selectedChallengeIdx] || linkedChallenges[0];
                  return (
                    <section style={{ marginTop: '1.75rem', paddingTop: '1.25rem', borderTop: '1px solid var(--border)' }}>
                      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.5rem', marginBottom: '0.85rem' }}>
                        <h3 style={{ margin: 0, display: 'flex', alignItems: 'center', gap: '0.45rem' }}>
                          <Code2 size={18} color="var(--accent)" />
                          {t('lessonChallengeHeading')} ({linkedChallenges.length})
                        </h3>
                        {onOpenChallengeInPractice && activeChallenge && (
                          <button
                            type="button"
                            className="btn-secondary"
                            onClick={() => onOpenChallengeInPractice(activeChallenge.id)}
                          >
                            {t('openInPracticeBtn')} →
                          </button>
                        )}
                      </div>
                      {linkedChallenges.length > 1 && (
                        <div style={{ display: 'flex', gap: '0.45rem', flexWrap: 'wrap', marginBottom: '0.85rem' }}>
                          {linkedChallenges.map((c, cIdx) => {
                            const isSel = cIdx === selectedChallengeIdx;
                            const isPassed = Boolean(c.submission?.passed);
                            return (
                              <button
                                key={c.id}
                                type="button"
                                className={isSel ? 'btn-primary' : 'btn-secondary'}
                                style={{ fontSize: '0.82rem', padding: '0.4rem 0.7rem' }}
                                onClick={() => setSelectedChallengeIdx(cIdx)}
                              >
                                {isPassed ? <CheckCircle2 size={13} /> : <Code2 size={13} />}
                                {pick(c.title)}
                              </button>
                            );
                          })}
                        </div>
                      )}
                      {activeChallenge && (
                        <GraderWorkspace
                          challenge={activeChallenge}
                          userId={userId}
                          onSubmissionSaved={() => {
                            onProgressUpdated();
                            const targetId = lesson.id;
                            api
                              .getChallenges({ lesson_id: targetId })
                              .then((res) => {
                                if (activeLessonIdRef.current === targetId) {
                                  setLinkedChallenges(res.challenges);
                                }
                              })
                              .catch(() => {});
                          }}
                        />
                      )}
                    </section>
                  );
                })()}
              </Suspense>
            </div>
          )}
        </div>

        <div role="tabpanel" aria-labelledby="lesson-tab-quiz" hidden={activeTab !== 'quiz'}>
          <div className="tab-panel-body">
            {(() => {
              const mistakeCount = lesson.quiz.filter(
                (q) => !isQuizQuestionCorrect(q),
              ).length;
              const displayedQuestions = lesson.quiz
                .map((q, qIdx) => ({ q, qIdx }))
                .filter(({ q }) => !(quizSubmitted && reviewMistakesOnly && isQuizQuestionCorrect(q)));
              return (
                <>
                  {displayedQuestions.map(({ q, qIdx }) => {
                    const shuffledOpts = deterministicShuffle(
                      q.options,
                      `quiz:${lesson.id}:${q.id}:${quizRetrySeed}`,
                    );
                    const hasTier2 = Boolean(q.tier2_prompt && q.tier2_options?.length);
                    const shuffledTier2 =
                      hasTier2 && q.tier2_options
                        ? deterministicShuffle(
                            q.tier2_options,
                            `tier2:${lesson.id}:${q.id}:${quizRetrySeed}`,
                          )
                        : [];
                    const tier1Chosen = answers[q.id];
                    const tier2Chosen = tier2Answers[q.id];
                    const misconceptionInfo = q.misconception_tag
                      ? MISCONCEPTION_CATALOG[q.misconception_tag]
                      : undefined;

                    return (
                      <div key={q.id} style={{ marginBottom: '1.6rem' }}>
                        <div style={{ fontWeight: 700, marginBottom: '0.6rem' }}>
                          {qIdx + 1}. <RichText text={pick(q.prompt)} inline />
                          {hasTier2 && (
                            <span
                              className="badge-chip"
                              style={{ marginLeft: '0.5rem', fontSize: '0.72rem' }}
                            >
                              Two-Tier Diagnostic
                            </span>
                          )}
                        </div>
                        {shuffledOpts.map(({ item: opt, origIdx }) => {
                          const chosen = tier1Chosen === origIdx;
                          const isRight = origIdx === q.correct_index;
                          let borderColor = 'var(--border)';
                          if (quizSubmitted) {
                            if (isRight) borderColor = 'var(--emerald)';
                            else if (chosen) borderColor = 'var(--rose)';
                          }
                          return (
                            <label
                              key={origIdx}
                              className="quiz-option"
                              style={{ borderColor }}
                            >
                              <input
                                type="radio"
                                name={q.id}
                                checked={chosen}
                                onChange={() =>
                                  setAnswers((prev) => ({ ...prev, [q.id]: origIdx }))
                                }
                              />
                              <span>
                                <RichText text={pick(opt)} inline />
                              </span>
                            </label>
                          );
                        })}

                        {/* Tier 2 Justification Follow-Up */}
                        {hasTier2 && (tier1Chosen !== undefined || quizSubmitted) && q.tier2_prompt && (
                          <div
                            style={{
                              marginTop: '0.65rem',
                              marginLeft: '1rem',
                              padding: '0.75rem 0.95rem',
                              borderRadius: 'var(--radius-sm)',
                              borderLeft: '3px solid var(--violet)',
                              background: 'var(--surface-alt)',
                            }}
                          >
                            <div style={{ fontWeight: 600, fontSize: '0.88rem', marginBottom: '0.45rem', color: 'var(--violet)' }}>
                              <RichText text={pick(q.tier2_prompt)} inline />
                            </div>
                            {shuffledTier2.map(({ item: t2Opt, origIdx: t2Orig }) => {
                              const t2Selected = tier2Chosen === t2Orig;
                              const t2Right = t2Orig === (q.tier2_correct_index ?? 0);
                              let t2Border = 'var(--border)';
                              if (quizSubmitted) {
                                if (t2Right) t2Border = 'var(--emerald)';
                                else if (t2Selected) t2Border = 'var(--rose)';
                              }
                              return (
                                <label
                                  key={t2Orig}
                                  className="quiz-option"
                                  style={{ borderColor: t2Border, fontSize: '0.85rem' }}
                                >
                                  <input
                                    type="radio"
                                    name={`${q.id}-tier2`}
                                    checked={t2Selected}
                                    onChange={() =>
                                      setTier2Answers((prev) => ({ ...prev, [q.id]: t2Orig }))
                                    }
                                  />
                                  <span>
                                    <RichText text={pick(t2Opt)} inline />
                                  </span>
                                </label>
                              );
                            })}
                            {quizSubmitted && q.tier2_explanation && (
                              <div style={{ marginTop: '0.45rem', fontSize: '0.84rem', color: 'var(--text-muted)' }}>
                                <RichText text={pick(q.tier2_explanation)} inline />
                              </div>
                            )}
                          </div>
                        )}

                        {quizSubmitted && (
                          <div className="callout-box" style={{ marginTop: '0.5rem' }}>
                            <RichText text={pick(q.explanation)} inline />
                            {misconceptionInfo && !isQuizQuestionCorrect(q) && (
                              <div
                                style={{
                                  marginTop: '0.5rem',
                                  paddingTop: '0.45rem',
                                  borderTop: '1px solid var(--border)',
                                  fontSize: '0.83rem',
                                  color: 'var(--amber)',
                                }}
                              >
                                <strong>
                                  {lang === 'es'
                                    ? 'Diagnóstico de Concepto Erróneo: '
                                    : 'Misconception Diagnosis: '}
                                  <RichText text={pick(misconceptionInfo.title)} inline />
                                </strong>
                                <div style={{ color: 'var(--text-muted)', marginTop: '0.2rem' }}>
                                  <RichText text={pick(misconceptionInfo.summary)} inline />
                                </div>
                              </div>
                            )}
                          </div>
                        )}
                      </div>
                    );
                  })}

                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', flexWrap: 'wrap' }}>
                    <button type="button" className="btn-primary" onClick={handleGradeQuiz}>
                      {t('submitQuiz')}
                    </button>
                    {quizScore !== null && (
                      <span className="impact-pill" style={{ fontSize: '0.92rem' }}>
                        {t('quizScoreMsg')}: {quizScore}%
                      </span>
                    )}
                    {quizSubmitted && mistakeCount > 0 && (
                      <button
                        type="button"
                        className="btn-secondary"
                        onClick={() => setReviewMistakesOnly((m) => !m)}
                      >
                        {reviewMistakesOnly
                          ? t('showAllQuestions')
                          : `${t('reviewMistakesOnly')} (${mistakeCount})`}
                      </button>
                    )}
                    {quizSubmitted && (
                      <button
                        type="button"
                        className="btn-secondary"
                        onClick={() => {
                          setAnswers({});
                          setTier2Answers({});
                          setQuizSubmitted(false);
                          setQuizScore(null);
                          setReviewMistakesOnly(false);
                          setQuizRetrySeed((s) => s + 1);
                        }}
                      >
                        {t('retryQuizBtn')}
                      </button>
                    )}
                  </div>

                  {lesson.problem_set && lesson.problem_set.length > 0 && (
                    <section style={{ marginTop: '2rem', paddingTop: '1.25rem', borderTop: '2px solid var(--border-strong)', display: 'grid', gap: '1rem' }}>
                      <div>
                        <h3 style={{ margin: '0 0 0.25rem', fontSize: '1.15rem' }}>
                          {lang === 'es'
                            ? 'Problemas Cuantitativos de Cátedra (Cálculo Abierto)'
                            : 'Quantitative University Problem Set (Open Numeric)'}
                        </h3>
                        <p style={{ margin: 0, fontSize: '0.88rem', color: 'var(--text-muted)' }}>
                          {lang === 'es'
                            ? 'Resuelve el cálculo exacto con tus propios parámetros antes de verificar; puedes regenerar parámetros para practicar indefinidamente.'
                            : 'Compute the exact result for your assigned parameters before checking; regenerate parameters anytime for extra practice.'}
                        </p>
                      </div>
                      {lesson.problem_set.map((nq, nIdx) => {
                        const seed = numericSeeds[nq.id] ?? nIdx;
                        const inst = resolveNumericInstance(nq, seed);
                        const savedRec = (pedagogy.numericProgress ?? {})[`${lesson.id}:${nq.id}`];
                        const fb = numericFeedback[nq.id];
                        const hasVariants = (nq.variants?.length ?? 0) > 1;
                        return (
                          <div key={nq.id} className="numeric-problem-card">
                            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: '0.5rem', flexWrap: 'wrap' }}>
                              <strong>
                                {lang === 'es' ? `Problema ${nIdx + 1}` : `Problem ${nIdx + 1}`}
                              </strong>
                              {savedRec?.solved && (
                                <span className="mini-tag" style={{ color: 'var(--success)', borderColor: 'var(--success)', fontWeight: 700 }}>
                                  ✓ {lang === 'es' ? 'Verificado' : 'Solved'}
                                </span>
                              )}
                            </div>
                            <div>
                              <RichText text={pick(inst.prompt)} inline />
                            </div>
                            <div style={{ display: 'flex', alignItems: 'center', gap: '0.55rem', flexWrap: 'wrap' }}>
                              <input
                                type="number"
                                step="any"
                                className="input-field"
                                style={{ minWidth: '160px', width: '200px', fontFamily: 'var(--font-mono)' }}
                                placeholder={lang === 'es' ? 'Resultado numérico...' : 'Numeric answer...'}
                                value={numericInputs[nq.id] ?? ''}
                                onChange={(e) =>
                                  setNumericInputs((prev) => ({ ...prev, [nq.id]: e.target.value }))
                                }
                              />
                              {nq.unit && <span className="mini-tag">{nq.unit}</span>}
                              <button
                                type="button"
                                className="btn-primary"
                                style={{ minHeight: '38px', padding: '0.35rem 0.9rem', fontSize: '0.85rem' }}
                                onClick={() => {
                                  const raw = (numericInputs[nq.id] ?? '').trim();
                                  const val = Number(raw);
                                  if (!raw || !Number.isFinite(val)) return;
                                  const ok = Math.abs(val - inst.expected) <= nq.tolerance;
                                  setNumericFeedback((prev) => ({
                                    ...prev,
                                    [nq.id]: {
                                      checked: true,
                                      correct: ok,
                                      expected: inst.expected,
                                      explanation: inst.explanation,
                                    },
                                  }));
                                  recordNumericAttempt(lesson.id, nq.id, ok, val);
                                  if (nq.misconception_tag) {
                                    recordMisconception(nq.misconception_tag, lesson.id, ok);
                                  }
                                }}
                              >
                                {lang === 'es' ? 'Verificar cálculo' : 'Check calculation'}
                              </button>
                              {hasVariants && (
                                <button
                                  type="button"
                                  className="btn-secondary"
                                  style={{ minHeight: '38px', padding: '0.35rem 0.75rem', fontSize: '0.82rem' }}
                                  onClick={() => {
                                    setNumericSeeds((prev) => ({
                                      ...prev,
                                      [nq.id]: (prev[nq.id] ?? nIdx) + 1,
                                    }));
                                    setNumericInputs((prev) => ({ ...prev, [nq.id]: '' }));
                                    setNumericFeedback((prev) => {
                                      const copy = { ...prev };
                                      delete copy[nq.id];
                                      return copy;
                                    });
                                  }}
                                >
                                  {lang === 'es' ? 'Nuevos parámetros' : 'New parameters'}
                                </button>
                              )}
                              <span style={{ fontSize: '0.78rem', color: 'var(--text-muted)' }}>
                                {lang === 'es' ? `Tolerancia: ±${nq.tolerance}` : `Tolerance: ±${nq.tolerance}`}
                              </span>
                            </div>
                            {inst.formulaHint && (
                              <details style={{ fontSize: '0.86rem' }}>
                                <summary style={{ cursor: 'pointer', color: 'var(--accent)', fontWeight: 600 }}>
                                  {lang === 'es' ? 'Ver pista de fórmula' : 'Show formula hint'}
                                </summary>
                                <div style={{ marginTop: '0.35rem', color: 'var(--text-muted)' }}>
                                  <RichText text={pick(inst.formulaHint)} inline />
                                </div>
                              </details>
                            )}
                            {fb?.checked && (
                              <div
                                className="callout-box"
                                style={{
                                  margin: 0,
                                  borderLeftColor: fb.correct ? 'var(--success)' : 'var(--danger)',
                                }}
                              >
                                <strong style={{ color: fb.correct ? 'var(--success)' : 'var(--danger)' }}>
                                  {fb.correct
                                    ? lang === 'es'
                                      ? '✓ Cálculo exacto dentro de tolerancia.'
                                      : '✓ Exact within tolerance.'
                                    : lang === 'es'
                                      ? `✗ Revisa tu cálculo (esperado: ${Number(fb.expected.toFixed(4))}).`
                                      : `✗ Check your algebra (expected: ${Number(fb.expected.toFixed(4))}).`}
                                </strong>{' '}
                                <RichText text={pick(fb.explanation)} inline />
                              </div>
                            )}
                          </div>
                        );
                      })}
                    </section>
                  )}
                </>
              );
            })()}
          </div>
        </div>

        <div role="tabpanel" aria-labelledby="lesson-tab-notes" hidden={activeTab !== 'notes'}>
          <div className="tab-panel-body">
            <h3 style={{ fontSize: '1.05rem', marginBottom: '0.5rem' }}>{t('notesTitle')}</h3>
            <textarea
              rows={7}
              value={noteText}
              onChange={(e) => {
                setNoteText(e.target.value);
                setNoteStatus('');
              }}
              placeholder={t('notesPlaceholder')}
              style={{
                width: '100%',
                padding: '0.85rem',
                borderRadius: 'var(--radius-sm)',
                border: '1px solid var(--border-strong)',
                background: 'var(--surface-alt)',
                resize: 'vertical',
              }}
            />
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginTop: '0.6rem' }}>
              <button type="button" className="btn-primary" onClick={handleSaveNote}>
                <Save size={15} />
                {t('saveNoteBtn')}
              </button>
              {noteStatus && <span style={{ color: 'var(--emerald)' }}>{noteStatus} ✓</span>}
            </div>

            <h3 style={{ fontSize: '1.05rem', margin: '1.75rem 0 0.75rem' }}>
              {t('relatedFrontierTitle')}
            </h3>
            {relatedRadar.length > 0 ? (
              <div className="radar-grid">
                {relatedRadar.map((item) => (
                  <article key={item.id} className="radar-card">
                    <div style={{ display: 'flex', justifyContent: 'space-between', gap: '0.5rem' }}>
                      <span className="badge-chip">{item.source}</span>
                      <span className="impact-pill">Impact {item.impact_score}</span>
                    </div>
                    <strong>{item.title}</strong>
                    <p style={{ margin: 0, fontSize: '0.88rem', color: 'var(--text-muted)' }}>
                      {lang === 'es' ? item.summary_es : item.summary_en}
                    </p>
                    <a href={item.url} target="_blank" rel="noreferrer" style={{ fontSize: '0.84rem' }}>
                      {item.published_at} · {lang === 'es' ? 'Abrir fuente' : 'Open source'} ↗
                    </a>
                  </article>
                ))}
              </div>
            ) : (
              <p style={{ color: 'var(--text-muted)' }}>-</p>
            )}

            {relatedMicro.length > 0 && (
              <div style={{ marginTop: '1.5rem' }}>
                <h3 style={{ fontSize: '1.05rem', marginBottom: '0.65rem' }}>
                  {t('microLessonsTitle')}
                </h3>
                <div style={{ display: 'grid', gap: '0.9rem' }}>
                  {relatedMicro.map((ml) => (
                    <MicroLessonCard key={ml.id} ml={ml} />
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Bottom Sequential Curriculum Navigation */}
      {(prevLesson || nextLesson) && (
        <nav
          className="card-panel"
          aria-label={lang === 'es' ? 'Navegación entre lecciones' : 'Lesson navigation'}
          style={{
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
            flexWrap: 'wrap',
            gap: '0.75rem',
          }}
        >
          {prevLesson ? (
            <button
              type="button"
              className="btn-secondary"
              onClick={() => onSelectLesson(prevLesson.id)}
            >
              <ArrowLeft size={15} />
              <span>
                {lang === 'es' ? 'Anterior: ' : 'Previous: '}
                <strong>{pick(prevLesson.title)}</strong>
              </span>
            </button>
          ) : (
            <div />
          )}

          {nextLesson && (
            <button
              type="button"
              className="btn-primary"
              onClick={() => onSelectLesson(nextLesson.id)}
            >
              <span>
                {lang === 'es' ? 'Siguiente: ' : 'Next: '}
                <strong>{pick(nextLesson.title)}</strong>
              </span>
              <ArrowRight size={15} />
            </button>
          )}
        </nav>
      )}
    </div>
  );
};
