import type {
  AiConfigStatus,
  AiTestResult,
  AuthSessionResponse,
  AuthUser,
  CircuitPreset,
  CodingChallenge,
  CohortItem,
  CohortLearnerRow,
  CohortSummaryResponse,
  ComplexEntry,
  FlashcardItem,
  FlashcardReviewState,
  GateSpec,
  GlobalSearchResponse,
  GradeResponse,
  HardwarePlatform,
  InstructorLearnerDetailResponse,
  LessonDetail,
  LinearAlgebraPreset,
  MicroLesson,
  NoiseConfig,
  ProgressSummary,
  QaoaLandscapeResponse,
  QaoaPointResponse,
  QmigratePreset,
  QmigrateResponse,
  RadarAlertsResponse,
  RadarItem,
  RadarStatus,
  SandboxChartData,
  SandboxTemplate,
  SimulationResponse,
  SkipQuestion,
  StimSampleResponse,
  StimThresholdResponse,
  TrackExamGradeResponse,
  TrackExamPaper,
  TrackExamSummary,
  TrackSummary,
  VqeLandscapeResponse,
  VqeStepResponse,
} from '../types';
import type { PedagogyState } from '../utils/pedagogyStore';

export class ApiError extends Error {
  status: number;

  constructor(message: string, status: number) {
    super(message);
    this.name = 'ApiError';
    this.status = status;
  }
}

let unauthorizedHandler: (() => void) | null = null;

export function setUnauthorizedHandler(handler: (() => void) | null): void {
  unauthorizedHandler = handler;
}

const SKIP_UNAUTHORIZED_PATHS = new Set([
  '/api/auth/login',
  '/api/auth/register',
  '/api/auth/session',
  '/api/auth/change-password',
]);

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(path, {
    credentials: 'same-origin',
    ...init,
    headers: { 'Content-Type': 'application/json', ...(init?.headers || {}) },
  });
  if (!res.ok) {
    const body = await res.text();
    let message = '';
    if (body) {
      let parsed: Record<string, unknown> | null;
      try {
        parsed = JSON.parse(body) as Record<string, unknown>;
      } catch {
        parsed = null;
      }
      if (typeof parsed?.detail === 'string') {
        message = parsed.detail;
      } else if (Array.isArray(parsed?.detail)) {
        message = parsed.detail
          .map((d: Record<string, unknown>) =>
            typeof d?.msg === 'string' ? d.msg : JSON.stringify(d),
          )
          .join('; ');
      } else {
        message = body;
      }
    }
    const cleanPath = path.split('?')[0];
    if (res.status === 401 && unauthorizedHandler && !SKIP_UNAUTHORIZED_PATHS.has(cleanPath)) {
      unauthorizedHandler();
    }
    throw new ApiError(message || `HTTP ${res.status}`, res.status);
  }
  return res.json() as Promise<T>;
}

export const api = {
  getHealth: () =>
    request<{
      status: string;
      qiskit_version: string;
      aer_version: string;
      db_backend: string;
      ai_provider: string | null;
    }>('/api/health'),

  getTracks: () => request<{ tracks: TrackSummary[] }>('/api/curriculum/tracks'),

  getLesson: (lessonId: string, signal?: AbortSignal) =>
    request<{
      lesson: LessonDetail;
      related_radar: RadarItem[];
      related_micro_lessons: MicroLesson[];
    }>(`/api/curriculum/lessons/${encodeURIComponent(lessonId)}`, { signal }),

  getHardware: () => request<{ platforms: HardwarePlatform[] }>('/api/curriculum/hardware'),

  getTrackExams: (signal?: AbortSignal) =>
    request<{ exams: TrackExamSummary[] }>('/api/curriculum/exams', { signal }),

  getTrackExamPaper: (trackId: string, variantSeed = 0, signal?: AbortSignal) =>
    request<{ exam: TrackExamPaper }>(
      `/api/curriculum/exams/${encodeURIComponent(trackId)}?variant_seed=${encodeURIComponent(String(variantSeed))}`,
      { signal },
    ),

  gradeTrackExam: (
    trackId: string,
    payload: {
      variant_seed: number;
      conceptual_answers: Record<string, number>;
      tier2_answers: Record<string, number>;
      quantitative_answers: Record<string, number | null>;
      code: string;
    },
  ) =>
    request<TrackExamGradeResponse>(
      `/api/curriculum/exams/${encodeURIComponent(trackId)}/grade`,
      {
        method: 'POST',
        body: JSON.stringify(payload),
      },
    ),

  getPresets: (signal?: AbortSignal) =>
    request<{
      circuits: CircuitPreset[];
      linear_algebra: LinearAlgebraPreset[];
      sandbox: SandboxTemplate[];
    }>('/api/quantum/presets', { signal }),

  simulateCircuit: (
    payload: {
      num_qubits: number;
      gates: GateSpec[];
      shots: number;
      noise: NoiseConfig;
    },
    signal?: AbortSignal,
  ) =>
    request<SimulationResponse>('/api/quantum/simulate', {
      method: 'POST',
      body: JSON.stringify(payload),
      signal,
    }),

  analyzeLinearAlgebra: (
    payload: {
      v1: ComplexEntry[];
      v2: ComplexEntry[];
      matrix?: ComplexEntry[][];
    },
    signal?: AbortSignal,
  ) =>
    request<Record<string, any>>('/api/quantum/linear-algebra', {
      method: 'POST',
      body: JSON.stringify(payload),
      signal,
    }),

  runSandbox: (code: string) =>
    request<{
      success: boolean;
      stdout: string;
      stderr: string;
      execution_ms: number;
      circuit_summary: {
        num_qubits: number;
        num_clbits: number;
        depth: number;
        gate_counts: Record<string, number>;
        ascii_diagram: string;
        openqasm3: string;
      } | null;
      chart_data: SandboxChartData | null;
    }>('/api/quantum/sandbox', {
      method: 'POST',
      body: JSON.stringify({ code }),
    }),

  runStimThreshold: (
    payload?: {
      distances?: number[];
      noise_rates?: number[];
      shots?: number;
      rounds_factor?: number;
      seed?: number;
    },
    signal?: AbortSignal,
  ) =>
    request<StimThresholdResponse>('/api/quantum/qec/stim-threshold', {
      method: 'POST',
      body: JSON.stringify(payload || {}),
      signal,
    }),

  runStimSample: (
    payload: {
      distance: number;
      rounds: number;
      noise_rate: number;
      shots?: number;
      seed?: number;
    },
    signal?: AbortSignal,
  ) =>
    request<StimSampleResponse>('/api/quantum/qec/stim-sample', {
      method: 'POST',
      body: JSON.stringify(payload),
      signal,
    }),

  getProgressSummary: () => request<ProgressSummary>('/api/progress/summary'),

  skipExam: (id: string, signal?: AbortSignal) =>
    request<{ questions: SkipQuestion[] }>(`/api/progress/lessons/${encodeURIComponent(id)}/skip-exam`, { signal }),
  gradeSkipExam: (id: string, answers: Record<string, number>) =>
    request<{ passed: boolean; correct: number; total: number }>(`/api/progress/lessons/${encodeURIComponent(id)}/skip-exam`, {
      method: 'POST', body: JSON.stringify({ answers }),
    }),

  updateLessonProgress: (
    lessonId: string,
    payload: { completed?: boolean; quiz_score?: number },
  ) =>
    request('/api/progress/lessons/' + encodeURIComponent(lessonId), {
      method: 'PUT',
      body: JSON.stringify(payload),
    }),

  updateLessonNote: (lessonId: string, content: string) =>
    request('/api/progress/notes/' + encodeURIComponent(lessonId), {
      method: 'PUT',
      body: JSON.stringify({ content }),
    }),

  saveCircuit: (payload: {
    name: string;
    description: string;
    num_qubits: number;
    gates: GateSpec[];
    noise: NoiseConfig;
  }) =>
    request('/api/progress/circuits', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  deleteCircuit: (circuitId: string) =>
    request('/api/progress/circuits/' + encodeURIComponent(circuitId), {
      method: 'DELETE',
    }),

  exportSnapshot: () => request<Record<string, any>>('/api/progress/export'),

  importSnapshot: (snapshot: Record<string, any>, mode: 'merge' | 'replace' = 'merge') =>
    request<{ imported: Record<string, number>; mode: string }>('/api/progress/import', {
      method: 'POST',
      body: JSON.stringify({ snapshot, mode }),
    }),

  getRadarItems: (
    params?: { specialization_id?: string; source_type?: string; search?: string },
    signal?: AbortSignal,
  ) => {
    const qs = new URLSearchParams();
    if (params?.specialization_id) qs.set('specialization_id', params.specialization_id);
    if (params?.source_type) qs.set('source_type', params.source_type);
    if (params?.search) qs.set('search', params.search);
    const suffix = qs.toString() ? `?${qs.toString()}` : '';
    return request<{ items: RadarItem[]; count: number }>(`/api/radar/items${suffix}`, {
      signal,
    });
  },

  getRadarStatus: (signal?: AbortSignal) =>
    request<RadarStatus>('/api/radar/status', { signal }),

  syncRadar: () =>
    request<{
      status: string;
      items_added: number;
      items_updated: number;
      sources: Record<string, { ok: boolean; count: number; error: string }>;
      finished_at: string;
    }>('/api/radar/sync', { method: 'POST' }),

  synthesizeItem: (itemId: string) =>
    request<{ micro_lesson: MicroLesson }>(
      `/api/radar/items/${encodeURIComponent(itemId)}/synthesize`,
      { method: 'POST' },
    ),

  listMicroLessons: (signal?: AbortSignal) =>
    request<{ micro_lessons: MicroLesson[] }>('/api/radar/micro-lessons', { signal }),

  deleteMicroLesson: (microId: string) =>
    request<{ deleted: boolean; id: string }>(
      `/api/radar/micro-lessons/${encodeURIComponent(microId)}`,
      { method: 'DELETE' },
    ),

  getRadarAlerts: () => request<RadarAlertsResponse>('/api/radar/alerts'),

  getAiConfig: () => request<AiConfigStatus>('/api/radar/ai-config'),

  updateAiConfig: (payload: {
    gemini_api_key?: string;
    openai_api_key?: string;
    clear_gemini?: boolean;
    clear_openai?: boolean;
  }) =>
    request<AiConfigStatus>('/api/radar/ai-config', {
      method: 'PUT',
      body: JSON.stringify(payload),
    }),

  testAiConfig: (payload: { provider?: 'gemini' | 'openai'; api_key?: string }) =>
    request<AiTestResult>('/api/radar/ai-test', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  getChallenges: (
    params?: { kind?: string; track_id?: string; lesson_id?: string },
    signal?: AbortSignal,
  ) => {
    const qs = new URLSearchParams();
    if (params?.kind) qs.set('kind', params.kind);
    if (params?.track_id) qs.set('track_id', params.track_id);
    if (params?.lesson_id) qs.set('lesson_id', params.lesson_id);
    const suffix = qs.toString() ? `?${qs.toString()}` : '';
    return request<{ challenges: CodingChallenge[]; count: number }>(
      `/api/practice/challenges${suffix}`,
      { signal },
    );
  },

  getChallengeSolution: (challengeId: string) =>
    request<{ challenge_id: string; reference_solution: string }>(
      `/api/practice/challenges/${encodeURIComponent(challengeId)}/solution`,
    ),

  gradeChallenge: (challengeId: string, code: string) =>
    request<GradeResponse>(`/api/practice/challenges/${encodeURIComponent(challengeId)}/grade`, {
      method: 'POST',
      body: JSON.stringify({ code }),
    }),

  getFlashcards: (trackId?: string) => {
    const suffix = trackId ? `?track_id=${encodeURIComponent(trackId)}` : '';
    return request<{
      flashcards: FlashcardItem[];
      summary: { total: number; due: number; mastered: number };
    }>(`/api/practice/flashcards${suffix}`);
  },

  reviewFlashcard: (cardId: string, rating: 1 | 2 | 3 | 4) =>
    request<{ review: FlashcardReviewState }>(
      `/api/practice/flashcards/${encodeURIComponent(cardId)}/review`,
      {
        method: 'POST',
        body: JSON.stringify({ rating }),
      },
    ),

  getVqeH2Landscape: (signal?: AbortSignal) =>
    request<VqeLandscapeResponse>('/api/quantum/landscapes/vqe-h2', { signal }),

  stepVqeH2: (theta: number, lr = 0.6, signal?: AbortSignal) =>
    request<VqeStepResponse>('/api/quantum/landscapes/vqe-step', {
      method: 'POST',
      body: JSON.stringify({ theta, lr }),
      signal,
    }),

  getQaoaK3Landscape: (signal?: AbortSignal) =>
    request<QaoaLandscapeResponse>('/api/quantum/landscapes/qaoa-k3', { signal }),

  evalQaoaK3Point: (gamma: number, beta: number, signal?: AbortSignal) =>
    request<QaoaPointResponse>('/api/quantum/landscapes/qaoa-point', {
      method: 'POST',
      body: JSON.stringify({ gamma, beta }),
      signal,
    }),

  getPedagogyState: () =>
    request<{ state: PedagogyState; updated_at: string | null }>('/api/progress/pedagogy'),

  savePedagogyState: (state: PedagogyState, mode: 'merge' | 'replace' = 'merge') =>
    request<{ state: PedagogyState; updated_at: string }>('/api/progress/pedagogy', {
      method: 'PUT',
      body: JSON.stringify({ state, mode }),
    }),

  getAuthSession: () => request<AuthSessionResponse>('/api/auth/session'),

  login: (payload: { username: string; password: string }) =>
    request<{ authenticated: boolean; user: AuthUser }>('/api/auth/login', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  register: (payload: {
    username: string;
    display_name: string;
    password: string;
    role: 'learner' | 'instructor';
    invite_code?: string;
    cohort_code?: string;
  }) =>
    request<{ authenticated: boolean; user: AuthUser }>('/api/auth/register', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  changePassword: (payload: { current_password: string; new_password: string }) =>
    request<{ updated: boolean; user: AuthUser }>('/api/auth/change-password', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  logout: () =>
    request<{ authenticated: boolean; user: null }>('/api/auth/logout', {
      method: 'POST',
    }),

  getInstructorCohort: (cohortId?: string, signal?: AbortSignal) => {
    const suffix = cohortId ? `?cohort_id=${encodeURIComponent(cohortId)}` : '';
    return request<CohortSummaryResponse>(`/api/instructor/cohort${suffix}`, { signal });
  },

  listCohorts: () => request<{ cohorts: CohortItem[] }>('/api/instructor/cohorts'),

  createCohort: (payload: { name: string; code?: string; description?: string }) =>
    request<CohortItem>('/api/instructor/cohorts', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  getInstructorLearnerDetail: (userId: string, signal?: AbortSignal) =>
    request<InstructorLearnerDetailResponse>(
      `/api/instructor/learners/${encodeURIComponent(userId)}`,
      { signal },
    ),

  manageInstructorLearner: (
    userId: string,
    payload: {
      role?: 'learner' | 'instructor';
      cohort_id?: string | null;
      reset_password?: string;
    },
  ) =>
    request<{ updated: boolean; learner: CohortLearnerRow }>(
      `/api/instructor/learners/${encodeURIComponent(userId)}`,
      {
        method: 'PATCH',
        body: JSON.stringify(payload),
      },
    ),

  searchCurriculum: (q: string, limit = 24, signal?: AbortSignal) => {
    const qs = new URLSearchParams({ q, limit: String(limit) });
    return request<GlobalSearchResponse>(`/api/curriculum/search?${qs.toString()}`, { signal });
  },

  getQmigratePresets: (signal?: AbortSignal) =>
    request<{ presets: QmigratePreset[] }>('/api/quantum/qmigrate/presets', { signal }),

  runQmigrate: (payload: {
    code: string;
    mode: 'python' | 'notebook';
    run_migrated_in_sandbox?: boolean;
  }) =>
    request<QmigrateResponse>('/api/quantum/qmigrate/run', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),
};
