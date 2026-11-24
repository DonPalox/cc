-- QuantaAtlas Multi-User Production Schema for PostgreSQL / Supabase
-- Aligned 1:1 with SQLAlchemy models (app/db/models.py) and Alembic 0002 migration.

create table if not exists public.cohorts (
  id varchar(64) primary key,
  name varchar(120) not null,
  code varchar(32) not null unique,
  description text not null default '',
  created_by varchar(64),
  created_at timestamptz not null default now()
);
create index if not exists ix_cohorts_code on public.cohorts (code);
create index if not exists ix_cohorts_created_by on public.cohorts (created_by);

create table if not exists public.user_profiles (
  id varchar(64) primary key,
  username varchar(80) not null unique,
  display_name varchar(120) not null,
  role varchar(24) not null default 'learner',
  password_hash varchar(256) not null default '',
  cohort_id varchar(64) references public.cohorts(id) on delete set null,
  created_at timestamptz not null default now(),
  last_active_at timestamptz not null default now()
);
alter table public.user_profiles
  add column if not exists cohort_id varchar(64) references public.cohorts(id) on delete set null;
create index if not exists ix_user_profiles_username on public.user_profiles (username);
create index if not exists ix_user_profiles_cohort_id on public.user_profiles (cohort_id);

alter table public.cohorts enable row level security;
alter table public.cohorts force row level security;
create policy cohorts_member_or_creator_select on public.cohorts
  for select to authenticated
  using (
    created_by = (select auth.uid())::text
    or exists (
      select 1 from public.user_profiles up
      where up.id = (select auth.uid())::text
        and (up.cohort_id = cohorts.id or up.role = 'instructor')
    )
  );

alter table public.user_profiles enable row level security;
alter table public.user_profiles force row level security;
revoke select (password_hash) on public.user_profiles from anon, authenticated;
create policy user_profiles_owner_select on public.user_profiles
  for select to authenticated
  using ((select auth.uid())::text = id);
create policy user_profiles_owner_update on public.user_profiles
  for update to authenticated
  using ((select auth.uid())::text = id)
  with check ((select auth.uid())::text = id);

create table if not exists public.user_pedagogy_state (
  user_id varchar(64) primary key references public.user_profiles(id) on delete cascade,
  state_json text not null default '{}',
  updated_at timestamptz not null default now()
);

alter table public.user_pedagogy_state enable row level security;
alter table public.user_pedagogy_state force row level security;
create policy user_pedagogy_state_owner_select on public.user_pedagogy_state
  for select to authenticated
  using ((select auth.uid())::text = user_id);
create policy user_pedagogy_state_owner_insert on public.user_pedagogy_state
  for insert to authenticated
  with check ((select auth.uid())::text = user_id);
create policy user_pedagogy_state_owner_update on public.user_pedagogy_state
  for update to authenticated
  using ((select auth.uid())::text = user_id)
  with check ((select auth.uid())::text = user_id);
create policy user_pedagogy_state_owner_delete on public.user_pedagogy_state
  for delete to authenticated
  using ((select auth.uid())::text = user_id);

insert into public.user_profiles (id, username, display_name, role, password_hash)
values ('local-default', 'local', 'Local Learner', 'instructor', '')
on conflict (id) do nothing;

create table if not exists public.lesson_progress (
  user_id varchar(64) not null default 'local-default' references public.user_profiles(id) on delete cascade,
  lesson_id varchar(120) not null,
  completed boolean not null default false,
  best_quiz_score integer not null default 0,
  attempts integer not null default 0,
  completed_at timestamptz,
  updated_at timestamptz not null default now(),
  primary key (user_id, lesson_id)
);
create index if not exists idx_lesson_progress_user_id on public.lesson_progress (user_id);

alter table public.lesson_progress enable row level security;
alter table public.lesson_progress force row level security;
create policy lesson_progress_owner_policy on public.lesson_progress
  for all to authenticated
  using ((select auth.uid())::text = user_id)
  with check ((select auth.uid())::text = user_id);

create table if not exists public.user_notes (
  user_id varchar(64) not null default 'local-default' references public.user_profiles(id) on delete cascade,
  lesson_id varchar(120) not null,
  content text not null default '',
  updated_at timestamptz not null default now(),
  primary key (user_id, lesson_id)
);
create index if not exists idx_user_notes_user_id on public.user_notes (user_id);

alter table public.user_notes enable row level security;
alter table public.user_notes force row level security;
create policy user_notes_owner_policy on public.user_notes
  for all to authenticated
  using ((select auth.uid())::text = user_id)
  with check ((select auth.uid())::text = user_id);

create table if not exists public.saved_circuits (
  id varchar(64) primary key,
  user_id varchar(64) not null default 'local-default' references public.user_profiles(id) on delete cascade,
  name varchar(160) not null,
  description text not null default '',
  num_qubits integer not null,
  gates_json text not null default '[]',
  noise_json text not null default '{}',
  created_at timestamptz not null default now()
);
create index if not exists ix_saved_circuits_user_id on public.saved_circuits (user_id);

alter table public.saved_circuits enable row level security;
alter table public.saved_circuits force row level security;
create policy saved_circuits_owner_policy on public.saved_circuits
  for all to authenticated
  using ((select auth.uid())::text = user_id)
  with check ((select auth.uid())::text = user_id);

create table if not exists public.challenge_submissions (
  user_id varchar(64) not null default 'local-default' references public.user_profiles(id) on delete cascade,
  challenge_id varchar(120) not null,
  passed boolean not null default false,
  passed_tests integer not null default 0,
  total_tests integer not null default 0,
  attempts integer not null default 0,
  last_code text not null default '',
  completed_at timestamptz,
  updated_at timestamptz not null default now(),
  primary key (user_id, challenge_id)
);
create index if not exists idx_challenge_submissions_user_id on public.challenge_submissions (user_id);

alter table public.challenge_submissions enable row level security;
alter table public.challenge_submissions force row level security;
create policy challenge_submissions_owner_policy on public.challenge_submissions
  for all to authenticated
  using ((select auth.uid())::text = user_id)
  with check ((select auth.uid())::text = user_id);

create table if not exists public.flashcard_reviews (
  user_id varchar(64) not null default 'local-default' references public.user_profiles(id) on delete cascade,
  card_id varchar(120) not null,
  ease_factor double precision not null default 2.5,
  interval_days integer not null default 0,
  repetitions integer not null default 0,
  due_at timestamptz not null default now(),
  last_rating integer not null default 0,
  total_reviews integer not null default 0,
  updated_at timestamptz not null default now(),
  primary key (user_id, card_id)
);
create index if not exists idx_flashcard_reviews_user_due on public.flashcard_reviews (user_id, due_at);

alter table public.flashcard_reviews enable row level security;
alter table public.flashcard_reviews force row level security;
create policy flashcard_reviews_owner_policy on public.flashcard_reviews
  for all to authenticated
  using ((select auth.uid())::text = user_id)
  with check ((select auth.uid())::text = user_id);

-- Shared Quantum Frontier Radar tables (public read, service_role write)
create table if not exists public.radar_items (
  id varchar(180) primary key,
  source varchar(120) not null,
  source_type varchar(40) not null,
  title varchar(500) not null,
  summary_en text not null,
  summary_es text not null,
  url varchar(600) not null,
  published_at varchar(64) not null,
  authors_json text not null default '[]',
  specialization_ids_json text not null default '[]',
  module_ids_json text not null default '[]',
  impact_score integer not null default 50,
  tags_json text not null default '[]',
  fetched_at timestamptz not null default now()
);
create index if not exists ix_radar_items_published_at on public.radar_items (published_at desc);
create index if not exists ix_radar_items_impact_score on public.radar_items (impact_score desc);

alter table public.radar_items enable row level security;
create policy radar_items_public_read on public.radar_items
  for select to anon, authenticated
  using (true);

create table if not exists public.micro_lessons (
  id varchar(120) primary key,
  radar_item_id varchar(180) not null references public.radar_items(id) on delete cascade,
  specialization_id varchar(80) not null,
  title_es varchar(300) not null,
  title_en varchar(300) not null,
  summary_es text not null,
  summary_en text not null,
  body_es text not null,
  body_en text not null,
  key_equations_json text not null default '[]',
  quiz_json text not null default '[]',
  generated_by varchar(40) not null,
  created_at timestamptz not null default now()
);
create index if not exists ix_micro_lessons_radar_item_id on public.micro_lessons (radar_item_id);
create index if not exists ix_micro_lessons_specialization_id on public.micro_lessons (specialization_id);

alter table public.micro_lessons enable row level security;
create policy micro_lessons_public_read on public.micro_lessons
  for select to anon, authenticated
  using (true);

create table if not exists public.sync_logs (
  id varchar(64) primary key,
  started_at timestamptz not null,
  finished_at timestamptz not null,
  items_added integer not null default 0,
  items_updated integer not null default 0,
  sources_json text not null default '{}',
  status varchar(32) not null default 'ok',
  error_message text not null default ''
);

alter table public.sync_logs enable row level security;
create policy sync_logs_public_read on public.sync_logs
  for select to anon, authenticated
  using (true);
