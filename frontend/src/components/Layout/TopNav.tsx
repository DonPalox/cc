import React, { useEffect, useState } from 'react';
import { LogOut, Moon, Search, Settings, Sun } from 'lucide-react';
import { useLanguage } from '../../i18n/LanguageContext';
import type { AuthSessionResponse, ThemePreference } from '../../types';

export type ActiveRoute = 'roadmap' | 'lesson' | 'practice' | 'labs' | 'hardware' | 'radar' | 'instructor';

interface TopNavProps {
  route: ActiveRoute;
  onNavigate: (route: ActiveRoute) => void;
  overallPercent: number;
  completedCount: number;
  totalCount: number;
  onOpenSearch: () => void;
  onOpenSettings: () => void;
  authSession?: AuthSessionResponse | null;
  onLogout?: () => void;
  theme: ThemePreference;
  onChangeTheme: (next: ThemePreference) => void;
}

export const TopNav: React.FC<TopNavProps> = ({
  route,
  onNavigate,
  overallPercent,
  completedCount,
  totalCount,
  onOpenSearch,
  onOpenSettings,
  authSession,
  onLogout,
  theme,
  onChangeTheme,
}) => {
  const { lang, setLang, t } = useLanguage();
  const [systemDark, setSystemDark] = useState<boolean>(() =>
    typeof window !== 'undefined' && window.matchMedia
      ? window.matchMedia('(prefers-color-scheme: dark)').matches
      : false,
  );

  useEffect(() => {
    if (typeof window === 'undefined' || !window.matchMedia) return;
    const mq = window.matchMedia('(prefers-color-scheme: dark)');
    const onChange = (e: MediaQueryListEvent) => setSystemDark(e.matches);
    mq.addEventListener('change', onChange);
    return () => mq.removeEventListener('change', onChange);
  }, []);

  const isDark = theme === 'dark' || (theme === 'system' && systemDark);
  const toggleLightDark = () => {
    onChangeTheme(isDark ? 'light' : 'dark');
  };

  const isProfilesAuthenticated = Boolean(
    authSession?.auth_mode === 'profiles' && authSession.authenticated && authSession.user,
  );
  const showInstructorNav = Boolean(
    isProfilesAuthenticated && authSession?.user?.role === 'instructor',
  );

  return (
    <header className="topbar">
      <div className="topbar-inner">
        <button
          type="button"
          className="brand-btn"
          onClick={() => onNavigate('roadmap')}
        >
          <span>
            <span className="brand-title">QuantaAtlas</span>
            <span className="brand-sub">{t('brandSubtitle')}</span>
          </span>
        </button>

        <nav className="primary-nav" aria-label={t('navPrimaryLabel')}>
          <button
            type="button"
            className="nav-btn"
            aria-current={route === 'roadmap' || route === 'lesson' ? 'page' : undefined}
            onClick={() => onNavigate('roadmap')}
          >
            {t('navRoadmap')}
          </button>
          <button
            type="button"
            className="nav-btn"
            aria-current={route === 'practice' ? 'page' : undefined}
            onClick={() => onNavigate('practice')}
          >
            {t('navPractice')}
          </button>
          <button
            type="button"
            className="nav-btn"
            aria-current={route === 'labs' ? 'page' : undefined}
            onClick={() => onNavigate('labs')}
          >
            {t('navLabs')}
          </button>
          <button
            type="button"
            className="nav-btn"
            aria-current={route === 'hardware' ? 'page' : undefined}
            onClick={() => onNavigate('hardware')}
          >
            {t('navHardware')}
          </button>
          <button
            type="button"
            className="nav-btn"
            aria-current={route === 'radar' ? 'page' : undefined}
            onClick={() => onNavigate('radar')}
          >
            {t('navRadar')}
          </button>
          {showInstructorNav && (
            <button
              type="button"
              className="nav-btn"
              aria-current={route === 'instructor' ? 'page' : undefined}
              onClick={() => onNavigate('instructor')}
            >
              {t('navInstructor')}
            </button>
          )}
        </nav>

        <div className="topbar-controls">
          <span className="mastery-pill" title={`${completedCount}/${totalCount}`}>
            {t('masteryLabel')}: {overallPercent}% ({completedCount}/{totalCount})
          </span>

          {isProfilesAuthenticated && authSession?.user && (
            <>
              <span className="badge-chip" title={authSession.user.username}>
                {authSession.user.display_name} ({authSession.user.role})
              </span>
              {onLogout && (
                <button
                  type="button"
                  className="icon-btn"
                  onClick={onLogout}
                  aria-label={t('authLogoutBtn')}
                >
                  <LogOut size={15} aria-hidden="true" />
                  <span>{t('authLogoutBtn')}</span>
                </button>
              )}
            </>
          )}

          <button
            type="button"
            className="icon-btn"
            onClick={toggleLightDark}
            aria-pressed={isDark}
            aria-label={
              isDark
                ? lang === 'es'
                  ? 'Cambiar a modo claro'
                  : 'Switch to light mode'
                : lang === 'es'
                  ? 'Cambiar a modo oscuro'
                  : 'Switch to dark mode'
            }
            title={
              isDark
                ? lang === 'es'
                  ? 'Cambiar a modo claro (papel)'
                  : 'Switch to light mode (paper)'
                : lang === 'es'
                  ? 'Cambiar a modo oscuro (nocturno)'
                  : 'Switch to dark mode (nocturnal)'
            }
          >
            {isDark ? <Sun size={16} aria-hidden="true" /> : <Moon size={16} aria-hidden="true" />}
            <span>{isDark ? t('themeLight') : t('themeDark')}</span>
          </button>

          <div className="lang-switch" role="group" aria-label={t('langSwitcherLabel')}>
            <button
              type="button"
              aria-pressed={lang === 'es'}
              onClick={() => setLang('es')}
            >
              ES
            </button>
            <button
              type="button"
              aria-pressed={lang === 'en'}
              onClick={() => setLang('en')}
            >
              EN
            </button>
          </div>

          <button
            type="button"
            className="icon-btn"
            onClick={onOpenSearch}
            aria-label={`${t('searchBtn')} (${t('searchShortcut')})`}
            title={`${t('searchBtn')} (${t('searchShortcut')})`}
          >
            <Search size={15} aria-hidden="true" />
            <span>{t('searchBtn')}</span>
            <kbd className="kbd-shortcut">{t('searchShortcut')}</kbd>
          </button>

          <button
            type="button"
            className="icon-btn"
            onClick={onOpenSettings}
            aria-label={t('settingsBtn')}
          >
            <Settings size={16} aria-hidden="true" />
            <span>{t('settingsBtn')}</span>
          </button>
        </div>
      </div>
    </header>
  );
};
