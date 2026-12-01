export type Lang = 'es' | 'en';
export type ThemePreference = 'system' | 'light' | 'dark';

export interface BiText {
  es: string;
  en: string;
}

export interface LessonSummary {
  id: string;
  track_id: string;
  order: number;
  title: BiText;
  summary: BiText;
  difficulty: 'beginner' | 'intermediate' | 'advanced' | 'frontier';
  estimated_minutes: number;
  prerequisites: string[];
  tags: string[];
}

export interface TrackSummary {
  id: string;
  category: 'core' | 'specialization';
  phase_order: number;
  title: BiText;
  subtitle: BiText;
  description: BiText;
  badge: string;
  color_token: string;
  prerequisites: string[];
  lessons: LessonSummary[];
}

export interface DerivationStep {
  label: BiText;
  explanation: BiText;
  equation?: string | null;
}

export interface FormalDerivation {
  title: BiText;
  summary?: BiText | null;
  steps: DerivationStep[];
  takeaway?: BiText | null;
}

export interface WorkedExample {
  title: BiText;
  problem: BiText;
  steps: DerivationStep[];
  result: BiText;
  verification_code?: string | null;
}

export interface NumericVariant {
  params: Record<string, number | string>;
  numeric_answer: number;
  explanation?: BiText | null;
}

export interface NumericQuestion {
  id: string;
  prompt: BiText;
  unit: string;
  numeric_answer: number;
  tolerance: number;
  formula_hint?: BiText | null;
  explanation: BiText;
  misconception_tag?: string | null;
  variants?: NumericVariant[];
}

export interface LessonSection {
  title: BiText;
  body: BiText;
  equations: string[];
  code_example: string | null;
  callout: BiText | null;
  checkpoint?: QuizQuestion | null;
  derivation?: FormalDerivation | null;
  worked_example?: WorkedExample | null;
}

export interface QuizQuestion {
  id: string;
  prompt: BiText;
  options: BiText[];
  correct_index: number;
  explanation: BiText;
  misconception_tag?: string | null;
  tier2_prompt?: BiText | null;
  tier2_options?: BiText[] | null;
  tier2_correct_index?: number | null;
  tier2_explanation?: BiText | null;
}

export type SkipQuestion = Pick<QuizQuestion, 'id' | 'prompt' | 'options' | 'tier2_prompt' | 'tier2_options'>;

export interface LabMission {
  id: string;
  title: BiText;
  poe_predict_prompt?: BiText | null;
  poe_predict_options: BiText[];
  poe_predict_correct?: number | null;
  goal: BiText;
  verify_kind:
    | 'circuit_state'
    | 'circuit_entangled'
    | 'circuit_noisy'
    | 'bloch_target'
    | 'bloch_mixed'
    | 'bb84_eve'
    | 'surface_decode'
    | 'vqe_accurate'
    | 'linalg_check'
    | 'sandbox_run'
    | 'hardware_explore'
    | 'manual_poe';
  verify_target?: Record<string, unknown>;
  verify_params?: Record<string, unknown>;
  explain_prompt?: BiText | null;
}

export interface LabPreset {
  kind:
    | 'linear_algebra'
    | 'bloch'
    | 'circuit'
    | 'sandbox'
    | 'hardware_compare'
    | 'surface_code'
    | 'bb84'
    | 'variational';
  preset_id: string | null;
  title: BiText;
  instructions: BiText;
  default_noise_enabled?: boolean;
  default_result_tab?: 'counts' | 'density' | 'qsphere' | 'circles' | null;
  missions?: LabMission[];
}

export interface Reference {
  title: string;
  authors_or_org: string;
  year: number;
  url: string;
}

export interface LessonDetail extends LessonSummary {
  learning_objectives: BiText[];
  sections: LessonSection[];
  lab: LabPreset;
  quiz: QuizQuestion[];
  problem_set?: NumericQuestion[];
  references: Reference[];
}

export interface TrackExamSummary {
  id: string;
  track_id: string;
  title: BiText;
  description: BiText;
  duration_minutes: number;
  passing_score: number;
  conceptual_count: number;
  quantitative_count: number;
  coding_challenge_id: string;
}

export interface TrackExamConceptualItem {
  id: string;
  prompt: BiText;
  options: BiText[];
  has_tier2: boolean;
  tier2_prompt?: BiText;
  tier2_options?: BiText[];
}

export interface TrackExamQuantitativeItem {
  id: string;
  prompt: BiText;
  unit: string;
  tolerance: number;
}

export interface TrackExamPaper {
  id: string;
  track_id: string;
  title: BiText;
  description: BiText;
  duration_minutes: number;
  passing_score: number;
  variant_seed: number;
  conceptual_questions: TrackExamConceptualItem[];
  quantitative_problems: TrackExamQuantitativeItem[];
  coding_task: {
    id: string;
    kind: 'exercise' | 'capstone';
    difficulty: string;
    estimated_minutes: number;
    title: BiText;
    prompt: BiText;
    milestones: BiText[];
    starter_code: string;
  };
}

export interface TrackExamGradeResponse {
  exam_id: string;
  track_id: string;
  variant_seed: number;
  passed: boolean;
  passing_score: number;
  overall_score: number;
  conceptual_score: number;
  quantitative_score: number;
  coding_score: number;
  conceptual_results: Array<{
    id: string;
    passed: boolean;
    correct_index: number;
    tier2_correct_index: number | null;
    explanation: BiText;
    tier2_explanation: BiText | null;
  }>;
  quantitative_results: Array<{
    id: string;
    passed: boolean;
    submitted: number | null;
    expected: number;
    tolerance: number;
    unit: string;
    explanation: BiText;
  }>;
  grade_response: Omit<GradeResponse, 'submission'>;
}

export interface RadarItem {
  id: string;
  source: string;
  source_type: string;
  title: string;
  summary_en: string;
  summary_es: string;
  url: string;
  published_at: string;
  authors: string[];
  specialization_ids: string[];
  module_ids: string[];
  impact_score: number;
  tags: string[];
  fetched_at: string;
}

export interface MicroLesson {
  id: string;
  radar_item_id: string;
  specialization_id: string;
  title_es: string;
  title_en: string;
  summary_es: string;
  summary_en: string;
  body_es: string;
  body_en: string;
  key_equations: string[];
  quiz: QuizQuestion[];
  generated_by: string;
  created_at: string;
}

export interface GateSpec {
  name: string;
  targets: number[];
  params?: number[];
  classical_bit?: number | null;
}

export interface NoiseConfig {
  enabled: boolean;
  depolarizing_1q: number;
  depolarizing_2q: number;
  readout_error: number;
  t1_us: number;
  t2_us: number;
}

export interface StateAmplitude {
  bitstring: string;
  re: number;
  im: number;
  prob: number;
  phase_rad: number;
}

export interface BlochQubitState {
  qubit: number;
  x: number;
  y: number;
  z: number;
  purity: number;
  entanglement_entropy_bits: number;
}

export interface DensityMatrixData {
  dim: number;
  labels: string[];
  re: number[][];
  im: number[][];
  abs: number[][];
  purity: number;
}

export interface StepSnapshot {
  step_index: number;
  gate_label: string;
  gate_index?: number | null;
  targets?: number[];
  statevector: StateAmplitude[];
  bloch_vectors: BlochQubitState[];
}

export interface SimulationResponse {
  num_qubits: number;
  shots: number;
  depth: number;
  gate_counts: Record<string, number>;
  two_qubit_gates: number;
  ascii_diagram: string;
  openqasm3: string;
  statevector: StateAmplitude[];
  bloch_vectors: BlochQubitState[];
  ideal_counts: Record<string, number>;
  noisy_counts: Record<string, number> | null;
  noise_metrics: {
    classical_fidelity: number;
    total_variation_distance: number;
    effective_t2_us: number;
    quantum_state_fidelity?: number | null;
    noisy_purity?: number | null;
  } | null;
  density_matrix_ideal: DensityMatrixData | null;
  density_matrix_noisy: DensityMatrixData | null;
  step_snapshots?: StepSnapshot[];
}

export interface VqeLandscapePoint {
  theta: number;
  energy: number;
}

export interface VqeLandscapeResponse {
  points: VqeLandscapePoint[];
  exact_e0: number;
  hf_energy: number;
  optimal_theta: number;
  chemical_accuracy_ha: number;
  hamiltonian_terms: { pauli: string; coeff: number }[];
}

export interface VqeStepResponse {
  theta: number;
  energy: number;
  gradient: number;
  next_theta: number;
  next_energy: number;
  error_mha: number;
  within_chemical_accuracy: boolean;
}

export interface QaoaLandscapeResponse {
  gammas: number[];
  betas: number[];
  grid: number[][];
  best_gamma: number;
  best_beta: number;
  best_cut_prob: number;
  uniform_cut_prob: number;
}

export interface QaoaBitstringProb {
  bitstring: string;
  prob: number;
  cut_edges: number;
  is_max_cut: boolean;
}

export interface QaoaPointResponse {
  gamma: number;
  beta: number;
  cut_probability: number;
  expected_cut_edges: number;
  probabilities: QaoaBitstringProb[];
}

export interface CircuitPreset {
  id: string;
  title: BiText;
  description: BiText;
  num_qubits: number;
  gates: GateSpec[];
}

export interface SandboxTemplate {
  id: string;
  title: BiText;
  code: string;
}

export interface ComplexEntry {
  re: number;
  im: number;
}

export interface LinearAlgebraPreset {
  id: string;
  title: BiText;
  v1: ComplexEntry[];
  v2: ComplexEntry[];
  matrix: ComplexEntry[][];
}

export interface HardwarePlatform {
  id: string;
  name: BiText;
  physical_qubit: BiText;
  t1_t2: BiText;
  fidelity_1q: string;
  fidelity_2q: string;
  gate_speed: BiText;
  connectivity: BiText;
  temperature: string;
  leaders: string;
  strengths: BiText;
  bottlenecks: BiText;
}

export interface ProgressRecord {
  lesson_id: string;
  completed: boolean;
  best_quiz_score: number;
  attempts: number;
  completed_at: string | null;
  updated_at: string;
}

export interface NoteRecord {
  lesson_id: string;
  content: string;
  updated_at: string;
}

export interface SavedCircuitRecord {
  id: string;
  name: string;
  description: string;
  num_qubits: number;
  gates: GateSpec[];
  noise: Partial<NoiseConfig>;
  created_at: string;
}

export interface PracticeStats {
  exercises_passed: number;
  exercises_total: number;
  capstones_passed: number;
  capstones_total: number;
  flashcards_due: number;
  flashcards_mastered: number;
  flashcards_total: number;
}

export interface ChallengeProgressItem {
  challenge_id: string;
  lesson_id: string | null;
  passed: boolean;
  attempts: number;
  passed_tests: number;
  total_tests: number;
}

export interface ProgressSummary {
  overall: { completed: number; total: number; percent: number; avg_quiz_score?: number };
  practice?: PracticeStats;
  tracks: { track_id: string; completed: number; total: number; percent: number }[];
  lessons: ProgressRecord[];
  notes: NoteRecord[];
  circuits: SavedCircuitRecord[];
  challenge_progress?: ChallengeProgressItem[];
}

export interface ChallengeSubmission {
  challenge_id: string;
  passed: boolean;
  passed_tests: number;
  total_tests: number;
  attempts: number;
  last_code: string;
  completed_at: string | null;
  updated_at: string;
}

export interface CodingChallenge {
  id: string;
  kind: 'exercise' | 'capstone';
  track_id: string;
  lesson_id: string | null;
  difficulty: 'beginner' | 'intermediate' | 'advanced' | 'frontier';
  estimated_minutes: number;
  title: BiText;
  prompt: BiText;
  milestones: BiText[];
  hints: BiText[];
  starter_code: string;
  submission: ChallengeSubmission | null;
}

export interface GradeTestResult {
  name_es: string;
  name_en: string;
  passed: boolean;
  detail: string;
}

export interface GradeResponse {
  challenge_id: string;
  passed: boolean;
  passed_tests: number;
  total_tests: number;
  results: GradeTestResult[];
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
  submission: ChallengeSubmission;
}

export interface FlashcardReviewState {
  card_id: string;
  ease_factor: number;
  interval_days: number;
  repetitions: number;
  due_at: string;
  last_rating: number;
  total_reviews: number;
  updated_at: string;
}

export interface FlashcardItem {
  id: string;
  track_id: string;
  lesson_id: string | null;
  tags: string[];
  front: BiText;
  front_tex: string | null;
  back: BiText;
  back_tex: string | null;
  is_due: boolean;
  review: FlashcardReviewState | null;
}

export interface RadarStatus {
  total_items: number;
  total_micro_lessons: number;
  ai_provider: string | null;
  ai_enabled: boolean;
  latest_sync: {
    id: string;
    started_at: string;
    finished_at: string;
    items_added: number;
    items_updated: number;
    sources: Record<string, { ok: boolean; count: number; error: string }>;
    status: string;
    error_message: string;
  } | null;
}

export interface RadarAlertsResponse {
  track_alert_counts: Record<string, number>;
  lesson_alert_counts: Record<string, number>;
  highlights: RadarItem[];
}

export interface AiConfigStatus {
  ai_provider: 'gemini' | 'openai' | null;
  gemini_configured: boolean;
  openai_configured: boolean;
  gemini_preview: string;
  openai_preview: string;
}

export interface AiTestResult {
  ok: boolean;
  provider: string;
  message: string;
}

export interface SandboxChartItem {
  label: string;
  value: number;
  prob: number;
}

export interface SandboxChartData {
  kind: 'bar';
  title: string;
  items: SandboxChartItem[];
}

export interface StimThresholdPoint {
  p: number;
  logical_errors: number;
  logical_error_rate: number;
}

export interface StimThresholdCurve {
  distance: number;
  points: StimThresholdPoint[];
}

export interface StimThresholdResponse {
  distances: number[];
  noise_rates: number[];
  shots: number;
  curves: StimThresholdCurve[];
  suppression_lambda: number | null;
  estimated_threshold: number | null;
  execution_ms: number;
  stim_version: string;
  pymatching_version: string;
}

export interface StimShotTrace {
  shot_index: number;
  fired_detectors: number[];
  fired_count: number;
  actual_flip: boolean;
  predicted_flip: boolean;
  decoded_ok: boolean;
}

export interface StimSampleResponse {
  distance: number;
  rounds: number;
  noise_rate: number;
  shots: number;
  logical_errors: number;
  logical_error_rate: number;
  avg_fired_detectors: number;
  num_qubits: number;
  num_detectors: number;
  num_observables: number;
  num_dem_errors: number;
  execution_ms: number;
  sample_traces: StimShotTrace[];
  stim_circuit_preview: string;
}

export interface AuthUser {
  id: string;
  username: string;
  display_name: string;
  role: 'learner' | 'instructor' | string;
  cohort_id?: string | null;
}

export interface AuthSessionResponse {
  auth_mode: 'local' | 'profiles';
  authenticated: boolean;
  has_any_profiles: boolean;
  instructor_code_required: boolean;
  instructor_registration_available?: boolean;
  user: AuthUser | null;
}

export interface CohortItem {
  id: string;
  name: string;
  code: string;
  description: string;
  created_by: string | null;
  member_count: number;
  created_at: string;
}

export interface CohortLearnerRow {
  user_id: string;
  username: string;
  display_name: string;
  role: string;
  cohort_id?: string | null;
  cohort_name?: string;
  lessons_completed: number;
  lessons_total: number;
  completion_percent: number;
  avg_quiz_score: number;
  quiz_attempted_lessons?: number;
  exercises_passed: number;
  exercises_total: number;
  capstones_passed: number;
  capstones_total: number;
  flashcards_mastered: number;
  flashcards_total: number;
  onboarding_profile?: string | null;
  missions_completed?: number;
  parsons_completed?: number;
  active_misconceptions?: number;
  last_active_at: string;
}

export interface CohortSummaryResponse {
  auth_mode: 'local' | 'profiles';
  selected_cohort_id?: string | null;
  cohorts?: CohortItem[];
  summary: {
    total_learners: number;
    avg_completion_percent: number;
    total_challenges_passed: number;
    avg_quiz_score: number;
  };
  tracks: {
    track_id: string;
    title: BiText;
    lessons_total: number;
    avg_completion_percent: number;
  }[];
  learners: CohortLearnerRow[];
}

export interface InstructorLearnerDetailResponse {
  learner: {
    user_id: string;
    username: string;
    display_name: string;
    role: string;
    cohort_id: string | null;
    cohort_name: string;
    created_at: string;
    last_active_at: string;
  };
  summary: ProgressSummary;
  pedagogy: Record<string, unknown>;
  pedagogy_updated_at: string | null;
  challenge_submissions: Array<{
    challenge_id: string;
    passed: boolean;
    passed_tests: number;
    total_tests: number;
    attempts: number;
    completed_at: string | null;
    updated_at: string;
  }>;
}

export interface GlobalSearchResultItem {
  id: string;
  kind: 'lesson' | 'exercise' | 'capstone' | 'exam' | 'radar' | 'misconception' | 'parsons';
  track_id: string;
  lesson_id?: string | null;
  title: BiText;
  subtitle: BiText;
  match_in?: string;
  equation?: string;
  score: number;
}

export interface GlobalSearchResponse {
  query: string;
  results: GlobalSearchResultItem[];
}

export interface QmigratePreset {
  id: string;
  mode: 'python' | 'notebook';
  title: BiText;
  description: BiText;
  tags: string[];
  code: string;
}

export interface QmigrateFinding {
  kind: 'change' | 'manual' | 'info' | string;
  rule: string;
  message: string;
  line: number | null;
  cell: number | null;
  location: string;
}

export interface QmigrateSandboxResult {
  success: boolean;
  stdout: string;
  stderr: string;
  execution_ms: number;
  circuit_summary?: GradeResponse['circuit_summary'];
  chart_data?: Record<string, unknown> | null;
}

export interface QmigrateResponse {
  mode: 'python' | 'notebook';
  changed: boolean;
  original: string;
  migrated: string;
  findings: QmigrateFinding[];
  changes_count: number;
  manual_count: number;
  requires: string[];
  unified_diff: string;
  sandbox_result?: QmigrateSandboxResult | null;
}
