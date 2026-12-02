import React, { Suspense, useCallback, useEffect, useState } from 'react';
import { api, setUnauthorizedHandler } from './api/client';
import { AuthGate } from './components/Auth/AuthGate';
import type { LabTabId } from './components/Labs/LabsView';
import { type ActiveRoute, TopNav } from './components/Layout/TopNav';
import type { PracticeTab } from './components/Practice/PracticeView';
import { RoadmapView } from './components/Roadmap/RoadmapView';
import { useLanguage } from './i18n/LanguageContext';
import type {
  AuthSessionResponse,
  ProgressSummary,
  RadarAlertsResponse,
  ThemePreference,
  TrackSummary,
} from './types';
import {
  cancelPendingPedagogySync,
  hydratePedagogyFromServer,
} from './utils/pedagogyStore';
import {
  type AppLocation,
  buildPath,
  parseLocation,
  routeFromNav,
} from './utils/router';

const LessonView = React.lazy(() =>
  import('./components/Lesson/LessonView').then((m) => ({ default: m.LessonView })),
);
const PracticeView = React.lazy(() =>
  import('./components/Practice/PracticeView').then((m) => ({ default: m.PracticeView })),
);
const LabsView = React.lazy(() =>
  import('./components/Labs/LabsView').then((m) => ({ default: m.LabsView })),
);
const HardwareTable = React.lazy(() =>
  import('./components/Visualizers/HardwareTable').then((m) => ({ default: m.HardwareTable })),
);
const RadarView = React.lazy(() =>
  import('./components/Radar/RadarView').then((m) => ({ default: m.RadarView })),
);
const SettingsDialog = React.lazy(() =>
  import('./components/Settings/SettingsDialog').then((m) => ({ default: m.SettingsDialog })),
);
const InstructorView = React.lazy(() =>
  import('./components/Instructor/InstructorView').then((m) => ({ default: m.InstructorView })),
);
const GlobalSearchDialog = React.lazy(() =>
  import('./components/Search/GlobalSearchDialog').then((m) => ({ default: m.GlobalSearchDialog })),
);

interface ErrorBoundaryState {
  error: Error | null;
}

class ViewErrorBoundary extends React.Component<
  {
    children: React.ReactNode;
    onReset: () => void;
    resetKey: string;
    title: string;
    resetLabel: string;
  },
  ErrorBoundaryState
> {
  state: ErrorBoundaryState = { error: null };

  static getDerivedStateFromError(error: Error): ErrorBoundaryState {
    return { error };
  }

  componentDidUpdate(prevProps: { resetKey: string }) {
    if (prevProps.resetKey !== this.props.resetKey && this.state.error !== null) {
      this.setState({ error: null });
    }
  }

  render() {
    if (this.state.error) {
      return (
        <div className="card-panel" role="alert">
          <h3 style={{ marginTop: 0, color: 'var(--rose)' }}>{this.props.title}</h3>
          <p style={{ color: 'var(--text-muted)', fontFamily: 'var(--font-mono)', fontSize: '0.84rem' }}>
            {this.state.error.message}
          </p>
          <button
            type="button"
            className="btn-primary"
            onClick={() => {
              this.setState({ error: null });
              this.props.onReset();
            }}
          >
            {this.props.resetLabel}
          </button>
        </div>
      );
    }
    return this.props.children;
  }
}

function readStoredTheme(): ThemePreference {
  try {
    const params = new URLSearchParams(window.location.search);
    const urlTheme = params.get('theme');
    if (urlTheme === 'light' || urlTheme === 'dark' || urlTheme === 'system') return urlTheme;
    const val = localStorage.getItem('color-scheme');
    if (val === 'light' || val === 'dark') return val;
  } catch {
    // ignore storage errors
  }
  return 'system';
}

function applyColorSchemeMeta(pref: ThemePreference) {
  const meta = document.querySelector('meta[name="color-scheme"]');
  if (meta) {
    meta.setAttribute('content', pref === 'system' ? 'light dark' : pref);
  }
  if (pref === 'light' || pref === 'dark') {
    document.documentElement.dataset.theme = pref;
  } else {
    delete document.documentElement.dataset.theme;
  }
}

export const App: React.FC = () => {
  const { t } = useLanguage();
  const initialLoc = parseLocation(window.location.pathname);

  const [route, setRoute] = useState<ActiveRoute>(initialLoc.route);
  const [selectedLessonId, setSelectedLessonId] = useState<string>(
    initialLoc.route === 'lesson' ? initialLoc.lessonId : 'math-complex-braket',
  );
  const [practiceTab, setPracticeTab] = useState<PracticeTab>(
    initialLoc.route === 'practice' ? initialLoc.practiceTab : 'grader',
  );
  const [practiceChallengeId, setPracticeChallengeId] = useState<string | null>(
    initialLoc.route === 'practice' ? initialLoc.challengeId : null,
  );
  const [labTab, setLabTab] = useState<LabTabId>(
    initialLoc.route === 'labs' ? initialLoc.labId : 'circuit',
  );
  const [sandboxInitialCode, setSandboxInitialCode] = useState<string | null>(null);
  const [sandboxCodeSource, setSandboxCodeSource] = useState<string | null>(null);

  const [tracks, setTracks] = useState<TrackSummary[]>([]);
  const [progress, setProgress] = useState<ProgressSummary | null>(null);
  const [radarAlerts, setRadarAlerts] = useState<RadarAlertsResponse | null>(null);
  const [authSession, setAuthSession] = useState<AuthSessionResponse | null>(null);
  const [authNotice, setAuthNotice] = useState<string | null>(null);
  const [sessionError, setSessionError] = useState<string | null>(null);
  const [offlineMode, setOfflineMode] = useState<boolean>(false);
  const [dataError, setDataError] = useState<string | null>(null);
  const [settingsOpen, setSettingsOpen] = useState<boolean>(false);
  const [searchOpen, setSearchOpen] = useState<boolean>(false);
  const [theme, setTheme] = useState<ThemePreference>(readStoredTheme);

  const applyLocation = useCallback((loc: AppLocation) => {
    setRoute(loc.route);
    if (loc.route === 'lesson') {
      setSelectedLessonId(loc.lessonId);
    } else if (loc.route === 'labs') {
      setLabTab(loc.labId);
    } else if (loc.route === 'practice') {
      setPracticeTab(loc.practiceTab);
      setPracticeChallengeId(loc.challengeId);
    }
  }, []);

  const navigateTo = useCallback(
    (loc: AppLocation, replace = false) => {
      applyLocation(loc);
      const nextPath = buildPath(loc);
      if (window.location.pathname !== nextPath) {
        if (replace) {
          window.history.replaceState(null, '', nextPath);
        } else {
          window.history.pushState(null, '', nextPath);
        }
      }
    },
    [applyLocation],
  );

  useEffect(() => {
    const onPopState = () => {
      applyLocation(parseLocation(window.location.pathname));
    };
    window.addEventListener('popstate', onPopState);
    return () => window.removeEventListener('popstate', onPopState);
  }, [applyLocation]);

  const loadData = useCallback(async (pedagogyUserId?: string, skipPedagogyHydrate = false) => {
    try {
      setDataError(null);
      const [trRes, prRes, alertRes] = await Promise.all([
        api.getTracks(),
        api.getProgressSummary(),
        api.getRadarAlerts().catch(() => null),
      ]);
      setTracks(trRes.tracks);
      setProgress(prRes);
      if (alertRes) setRadarAlerts(alertRes);
      if (!skipPedagogyHydrate && pedagogyUserId) {
        void hydratePedagogyFromServer(pedagogyUserId);
      }
    } catch (err) {
      setDataError(err instanceof Error ? err.message : String(err));
    }
  }, []);

  const refreshProgress = useCallback(() => {
    void loadData(authSession?.user?.id, true);
  }, [loadData, authSession?.user?.id]);

  const bootstrapSession = useCallback(async () => {
    setSessionError(null);
    try {
      const sess = await api.getAuthSession();
      setOfflineMode(false);
      setAuthSession(sess);
      if (sess.authenticated) {
        await loadData(sess.user?.id);
      }
    } catch (err) {
      try {
        const cachedTracks = await api.getTracks();
        if (cachedTracks.tracks.length > 0) {
          setTracks(cachedTracks.tracks);
          setAuthSession(null);
          setProgress(null);
          setOfflineMode(true);
          setSessionError(null);
          return;
        }
      } catch {
        // No cached curriculum available; surface unreachable error below.
      }
      setOfflineMode(false);
      setAuthSession(null);
      setSessionError(err instanceof Error ? err.message : String(err));
    }
  }, [loadData]);

  useEffect(() => {
    setUnauthorizedHandler(() => {
      cancelPendingPedagogySync();
      setProgress(null);
      setAuthSession((prev) =>
        prev ? { ...prev, authenticated: false, user: null } : null,
      );
      setAuthNotice(t('sessionExpiredNotice'));
    });
    return () => setUnauthorizedHandler(null);
  }, [t]);

  useEffect(() => {
    const titleByRoute: Record<ActiveRoute, string> = {
      roadmap: t('navRoadmap'),
      lesson: selectedLessonId,
      practice: t('navPractice'),
      labs: t('navLabs'),
      hardware: t('navHardware'),
      radar: t('navRadar'),
      instructor: t('navInstructor'),
    };
    document.title = `${titleByRoute[route]} | QuantaAtlas`;
  }, [route, selectedLessonId, t]);

  useEffect(() => {
    void bootstrapSession();
  }, [bootstrapSession]);

  useEffect(() => {
    applyColorSchemeMeta(theme);
  }, [theme]);

  useEffect(() => {
    const onStorage = (e: StorageEvent) => {
      if (e.key === 'color-scheme') {
        const next: ThemePreference =
          e.newValue === 'light' || e.newValue === 'dark' ? e.newValue : 'system';
        setTheme(next);
        applyColorSchemeMeta(next);
      }
    };
    window.addEventListener('storage', onStorage);
    return () => window.removeEventListener('storage', onStorage);
  }, []);

  const handleChangeTheme = (next: ThemePreference) => {
    setTheme(next);
    applyColorSchemeMeta(next);
    try {
      if (next === 'system') {
        localStorage.removeItem('color-scheme');
      } else {
        localStorage.setItem('color-scheme', next);
      }
    } catch {
      // ignore storage errors
    }
  };

  const scrollToTop = () => {
    const prefersReduced =
      typeof window !== 'undefined' &&
      window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
    window.scrollTo({ top: 0, behavior: prefersReduced ? 'auto' : 'smooth' });
  };

  const openLesson = (lessonId: string) => {
    navigateTo({ route: 'lesson', lessonId });
    scrollToTop();
  };

  const openPractice = (tab: PracticeTab = 'grader', challengeId: string | null = null) => {
    navigateTo({ route: 'practice', practiceTab: tab, challengeId });
    scrollToTop();
  };

  const openCodeInSandbox = (code: string, sourceTitle: string) => {
    setSandboxInitialCode(code);
    setSandboxCodeSource(sourceTitle);
    navigateTo({ route: 'labs', labId: 'sandbox' });
    scrollToTop();
  };

  const handleLogout = async () => {
    cancelPendingPedagogySync();
    try {
      await api.logout();
    } catch {
      // ignore logout transport errors while clearing client state
    }
    setAuthNotice(null);
    setProgress(null);
    setSandboxInitialCode(null);
    setSandboxCodeSource(null);
    setPracticeChallengeId(null);
    await bootstrapSession();
    navigateTo({ route: 'roadmap' }, true);
  };

  const blockedByAuth = Boolean(
    authSession && authSession.auth_mode === 'profiles' && !authSession.authenticated,
  );
  const isInstructor = Boolean(
    authSession?.user?.id === 'local-default' || authSession?.user?.role === 'instructor',
  );

  useEffect(() => {
    const onGlobalKeyDown = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
        if (blockedByAuth) return;
        e.preventDefault();
        setSearchOpen(true);
      }
    };
    window.addEventListener('keydown', onGlobalKeyDown);
    return () => window.removeEventListener('keydown', onGlobalKeyDown);
  }, [blockedByAuth]);

  return (
    <div className="app-shell">
      <a href="#main-content" className="skip-link visually-hidden">
        {t('skipToContent')}
      </a>
      <TopNav
        route={route}
        onNavigate={(nextRoute) => {
          navigateTo(routeFromNav(nextRoute));
          scrollToTop();
        }}
        overallPercent={progress?.overall.percent ?? 0}
        completedCount={progress?.overall.completed ?? 0}
        totalCount={progress?.overall.total ?? 46}
        onOpenSearch={() => setSearchOpen(true)}
        onOpenSettings={() => setSettingsOpen(true)}
        authSession={authSession}
        onLogout={handleLogout}
        theme={theme}
        onChangeTheme={handleChangeTheme}
      />

      <main id="main-content" className="main-content" tabIndex={-1}>
        {sessionError ? (
          <div className="card-panel" role="alert">
            <h3 style={{ marginTop: 0, color: 'var(--rose)' }}>
              {t('serverUnreachableTitle')}
            </h3>
            <p style={{ color: 'var(--text-muted)', fontFamily: 'var(--font-mono)', fontSize: '0.84rem' }}>
              {sessionError}
            </p>
            <button type="button" className="btn-primary" onClick={() => void bootstrapSession()}>
              {t('retryBtn')}
            </button>
          </div>
        ) : !authSession && !offlineMode ? (
          <div className="card-panel">
            <p style={{ color: 'var(--text-muted)', margin: 0 }}>{t('loadingApp')}</p>
          </div>
        ) : blockedByAuth ? (
          <AuthGate
            sessionInfo={authSession!}
            notice={authNotice}
            onAuthenticated={async (user) => {
              setAuthNotice(null);
              setOfflineMode(false);
              setAuthSession({
                ...authSession!,
                authenticated: true,
                has_any_profiles: true,
                user,
              });
              await loadData(user.id);
            }}
          />
        ) : (
          <>
            {offlineMode && (
              <div
                className="card-panel"
                role="status"
                style={{
                  marginBottom: '1rem',
                  display: 'flex',
                  justifyContent: 'space-between',
                  alignItems: 'center',
                  gap: '0.75rem',
                  flexWrap: 'wrap',
                  borderColor: 'var(--amber)',
                }}
              >
                <span style={{ color: 'var(--amber)', fontSize: '0.88rem', fontWeight: 600 }}>
                  {t('offlineReadOnlyBanner')}
                </span>
                <button type="button" className="btn-secondary" onClick={() => void bootstrapSession()}>
                  {t('reconnectBtn')}
                </button>
              </div>
            )}
            {dataError && (
              <div className="card-panel" role="alert" style={{ marginBottom: '1rem', display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: '0.75rem', flexWrap: 'wrap' }}>
                <span style={{ color: 'var(--rose)', fontSize: '0.88rem' }}>{dataError}</span>
                <button type="button" className="btn-secondary" onClick={() => void loadData(authSession?.user?.id)}>
                  {t('retryBtn')}
                </button>
              </div>
            )}

            {route === 'roadmap' && (
              <RoadmapView
                tracks={tracks}
                progress={progress}
                alerts={radarAlerts}
                userId={authSession?.user?.id}
                authUser={authSession?.user ?? null}
                onSelectLesson={openLesson}
                onOpenSimulator={() => navigateTo({ route: 'labs', labId: 'circuit' })}
                onOpenPractice={(tab) => openPractice(tab, null)}
                onOpenRadar={() => navigateTo({ route: 'radar' })}
              />
            )}

            <ViewErrorBoundary
              resetKey={`${route}:${selectedLessonId}:${labTab}:${practiceTab}`}
              title={t('viewRenderErrorTitle')}
              resetLabel={t('backToRoadmap')}
              onReset={() => navigateTo({ route: 'roadmap' })}
            >
              <Suspense
                fallback={
                  <div className="card-panel">
                    <p style={{ color: 'var(--text-muted)', margin: 0 }}>{t('loadingWorkspace')}</p>
                  </div>
                }
              >
                {route === 'lesson' && (
                  <LessonView key={`${authSession?.user?.id}:${selectedLessonId}`}
                    lessonId={selectedLessonId}
                    progress={progress}
                    tracks={tracks}
                    userId={authSession?.user?.id}
                    offlineMode={offlineMode}
                    onBack={() => navigateTo({ route: 'roadmap' })}
                    onProgressUpdated={refreshProgress}
                    onSelectLesson={openLesson}
                    onOpenChallengeInPractice={(cid) => openPractice('grader', cid)}
                    onOpenCodeInSandbox={openCodeInSandbox}
                  />
                )}

                {route === 'practice' &&
                  (offlineMode ? (
                    <div className="card-panel" role="status">
                      <p style={{ color: 'var(--text-muted)', marginTop: 0 }}>
                        {t('offlineViewUnavailable')}
                      </p>
                      <button
                        type="button"
                        className="btn-secondary"
                        onClick={() => navigateTo({ route: 'roadmap' })}
                      >
                        {t('backToRoadmap')}
                      </button>
                    </div>
                  ) : (
                    <PracticeView
                      tracks={tracks}
                      initialTab={practiceTab}
                      initialChallengeId={practiceChallengeId}
                      userId={authSession?.user?.id}
                      onPracticeUpdated={refreshProgress}
                      onLocationChange={(tab, cid) =>
                        navigateTo({ route: 'practice', practiceTab: tab, challengeId: cid }, true)
                      }
                    />
                  ))}

                {route === 'labs' &&
                  (offlineMode ? (
                    <div className="card-panel" role="status">
                      <p style={{ color: 'var(--text-muted)', marginTop: 0 }}>
                        {t('offlineViewUnavailable')}
                      </p>
                      <button
                        type="button"
                        className="btn-secondary"
                        onClick={() => navigateTo({ route: 'roadmap' })}
                      >
                        {t('backToRoadmap')}
                      </button>
                    </div>
                  ) : (
                    <LabsView
                      initialLab={labTab}
                      onLabChange={(nextLab) => navigateTo({ route: 'labs', labId: nextLab }, true)}
                      sandboxInitialCode={sandboxInitialCode}
                      sandboxCodeSource={sandboxCodeSource}
                      savedCircuits={progress?.circuits || []}
                      onSavedCircuitsChanged={refreshProgress}
                    />
                  ))}

                {route === 'hardware' && <HardwareTable />}

                {route === 'radar' &&
                  (offlineMode ? (
                    <div className="card-panel" role="status">
                      <p style={{ color: 'var(--text-muted)', marginTop: 0 }}>
                        {t('offlineViewUnavailable')}
                      </p>
                      <button
                        type="button"
                        className="btn-secondary"
                        onClick={() => navigateTo({ route: 'roadmap' })}
                      >
                        {t('backToRoadmap')}
                      </button>
                    </div>
                  ) : (
                    <RadarView tracks={tracks} isInstructor={isInstructor} />
                  ))}

                {route === 'instructor' &&
                  (isInstructor ? (
                    <InstructorView />
                  ) : (
                    <div className="card-panel" role="alert">
                      <p style={{ color: 'var(--rose)', fontWeight: 600, marginTop: 0 }}>
                        {t('instructorAccessDenied')}
                      </p>
                      <button
                        type="button"
                        className="btn-secondary"
                        onClick={() => navigateTo({ route: 'roadmap' })}
                      >
                        {t('backToRoadmap')}
                      </button>
                    </div>
                  ))}
              </Suspense>
            </ViewErrorBoundary>
          </>
        )}
      </main>

      <footer className="app-footer">
        <div className="app-footer-inner">
          <span>{t('footerTagline')}</span>
          <div className="app-footer-links">
            <button type="button" className="footer-link-btn" onClick={() => navigateTo({ route: 'roadmap' })}>
              {t('navRoadmap')}
            </button>
            <button
              type="button"
              className="footer-link-btn"
              onClick={() => navigateTo({ route: 'practice', practiceTab: 'grader', challengeId: null })}
            >
              {t('navPractice')}
            </button>
            <button
              type="button"
              className="footer-link-btn"
              onClick={() => navigateTo({ route: 'labs', labId: 'circuit' })}
            >
              {t('navLabs')}
            </button>
            <button type="button" className="footer-link-btn" onClick={() => navigateTo({ route: 'hardware' })}>
              {t('navHardware')}
            </button>
            <button type="button" className="footer-link-btn" onClick={() => navigateTo({ route: 'radar' })}>
              {t('navRadar')}
            </button>
          </div>
        </div>
      </footer>

      <Suspense fallback={null}>
        {settingsOpen && (
          <SettingsDialog
            open={settingsOpen}
            onClose={() => setSettingsOpen(false)}
            theme={theme}
            onChangeTheme={handleChangeTheme}
            userId={authSession?.user?.id}
            authMode={authSession?.auth_mode}
            onDataImported={(mode) =>
              void loadData(authSession?.user?.id, mode === 'replace')
            }
            isInstructor={isInstructor}
            onOpenInstructor={() => navigateTo({ route: 'instructor' })}
          />
        )}
        {searchOpen && (
          <GlobalSearchDialog
            open={searchOpen}
            onClose={() => setSearchOpen(false)}
            onSelectLesson={openLesson}
            onSelectChallenge={(kind, cid) =>
              openPractice(kind === 'capstone' ? 'capstones' : 'grader', cid)
            }
            onSelectParsons={() => openPractice('parsons', null)}
            onSelectExam={() => openPractice('exams', null)}
            onSelectRadar={() => {
              navigateTo({ route: 'radar' });
              scrollToTop();
            }}
          />
        )}
      </Suspense>
    </div>
  );
};

export default App;
