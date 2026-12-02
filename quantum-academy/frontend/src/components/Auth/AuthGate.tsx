import React, { useRef, useState } from 'react';
import { Eye, EyeOff, LogIn, ShieldCheck, UserPlus } from 'lucide-react';
import { api } from '../../api/client';
import { useLanguage } from '../../i18n/LanguageContext';
import type { AuthSessionResponse, AuthUser } from '../../types';

interface AuthGateProps {
  sessionInfo: AuthSessionResponse;
  notice?: string | null;
  onAuthenticated: (user: AuthUser) => void;
}

export const AuthGate: React.FC<AuthGateProps> = ({ sessionInfo, notice, onAuthenticated }) => {
  const { lang, t } = useLanguage();
  const instructorAllowed = sessionInfo.instructor_registration_available !== false;
  const [mode, setMode] = useState<'login' | 'register'>(
    sessionInfo.has_any_profiles ? 'login' : 'register',
  );
  const [username, setUsername] = useState<string>('');
  const [displayName, setDisplayName] = useState<string>('');
  const [password, setPassword] = useState<string>('');
  const [role, setRole] = useState<'learner' | 'instructor'>(
    sessionInfo.has_any_profiles ? 'learner' : 'instructor',
  );
  const [inviteCode, setInviteCode] = useState<string>('');
  const [cohortCode, setCohortCode] = useState<string>('');
  const [showPassword, setShowPassword] = useState<boolean>(false);
  const [busy, setBusy] = useState<boolean>(false);
  const [errorMsg, setErrorMsg] = useState<string>('');

  const usernameRef = useRef<HTMLInputElement | null>(null);

  const effectiveRole: 'learner' | 'instructor' = !sessionInfo.has_any_profiles
    ? 'instructor'
    : instructorAllowed
      ? role
      : 'learner';

  const switchMode = (next: 'login' | 'register') => {
    setMode(next);
    setErrorMsg('');
  };

  const handleSubmit = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    if (busy) return;
    setErrorMsg('');
    setBusy(true);
    try {
      const res =
        mode === 'register'
          ? await api.register({
              username: username.trim().toLowerCase(),
              display_name: displayName.trim() || username.trim(),
              password,
              role: effectiveRole,
              invite_code: effectiveRole === 'instructor' ? inviteCode : undefined,
              cohort_code: effectiveRole === 'learner' && cohortCode.trim() ? cohortCode.trim() : undefined,
            })
          : await api.login({
              username: username.trim().toLowerCase(),
              password,
            });
      onAuthenticated(res.user);
    } catch (err) {
      const raw = String(err instanceof Error ? err.message : err);
      try {
        const parsed = JSON.parse(raw);
        setErrorMsg(parsed.detail || raw);
      } catch {
        setErrorMsg(raw);
      }
      usernameRef.current?.focus();
    } finally {
      setBusy(false);
    }
  };

  return (
    <div style={{ maxWidth: '480px', marginInline: 'auto', marginTop: '1.5rem' }}>
      <div className="card-panel">
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.55rem', marginBottom: '0.5rem' }}>
          <ShieldCheck size={20} color="var(--accent)" />
          <h1 id="auth-form-heading" style={{ fontSize: '1.3rem', margin: 0 }}>
            {mode === 'login' ? t('authTitleLogin') : t('authTitleRegister')}
          </h1>
        </div>

        {notice && !errorMsg && (
          <div role="status" className="callout-box" style={{ marginBottom: '1rem', fontSize: '0.86rem' }}>
            {notice}
          </div>
        )}

        {!sessionInfo.has_any_profiles && (
          <div className="callout-box" style={{ marginBottom: '1rem', fontSize: '0.86rem' }}>
            {t('authFirstAdminNote')}
          </div>
        )}

        {errorMsg && (
          <div
            role="alert"
            aria-live="assertive"
            className="callout-box"
            style={{
              marginBottom: '1rem',
              borderColor: 'var(--rose)',
              color: 'var(--rose)',
              fontSize: '0.88rem',
            }}
          >
            {errorMsg}
          </div>
        )}

        <form method="POST" onSubmit={handleSubmit} aria-labelledby="auth-form-heading">
          <div style={{ display: 'flex', flexDirection: 'column', gap: '0.3rem', marginBlockEnd: '1rem' }}>
            <label htmlFor="auth-username" style={{ fontWeight: 600, fontSize: '0.88rem' }}>
              {t('authUsernameLabel')} *
            </label>
            {mode === 'register' && (
              <p id="auth-username-hint" className="field-hint">
                {lang === 'es'
                  ? '2–64 caracteres minúsculos (a-z, 0-9, ., _, -). No uses "local".'
                  : '2–64 lowercase chars (a-z, 0-9, ., _, -). Cannot be "local".'}
              </p>
            )}
            <input
              ref={usernameRef}
              id="auth-username"
              name="username"
              type="text"
              className="input-field"
              value={username}
              onChange={(e) => {
                setUsername(e.target.value);
                if (errorMsg) setErrorMsg('');
              }}
              autoComplete="username"
              autoCorrect="off"
              autoCapitalize="none"
              spellCheck={false}
              minLength={2}
              maxLength={64}
              pattern={mode === 'register' ? '[a-zA-Z0-9._-]{2,64}' : undefined}
              enterKeyHint="next"
              aria-describedby={mode === 'register' ? 'auth-username-hint' : undefined}
              aria-invalid={errorMsg ? 'true' : undefined}
              required
            />
          </div>

          {mode === 'register' && (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '0.3rem', marginBlockEnd: '1rem' }}>
              <label htmlFor="auth-display-name" style={{ fontWeight: 600, fontSize: '0.88rem' }}>
                {t('authDisplayNameLabel')} *
              </label>
              <input
                id="auth-display-name"
                name="display_name"
                type="text"
                className="input-field"
                value={displayName}
                onChange={(e) => setDisplayName(e.target.value)}
                autoComplete="name"
                maxLength={120}
                enterKeyHint="next"
                required
              />
            </div>
          )}

          <div style={{ display: 'flex', flexDirection: 'column', gap: '0.3rem', marginBlockEnd: '1rem' }}>
            <label htmlFor="auth-password" style={{ fontWeight: 600, fontSize: '0.88rem' }}>
              {t('authPasswordLabel')} *
            </label>
            {mode === 'register' && (
              <p id="auth-password-hint" className="field-hint">
                {lang === 'es' ? 'Mínimo 4 caracteres.' : 'At least 4 characters.'}
              </p>
            )}
            <div style={{ display: 'flex', gap: '0.45rem', alignItems: 'center' }}>
              <input
                id="auth-password"
                name="password"
                type={showPassword ? 'text' : 'password'}
                className="input-field"
                style={{ flex: 1, minWidth: '160px' }}
                value={password}
                onChange={(e) => {
                  setPassword(e.target.value);
                  if (errorMsg) setErrorMsg('');
                }}
                autoComplete={mode === 'register' ? 'new-password' : 'current-password'}
                minLength={mode === 'register' ? 4 : 1}
                maxLength={128}
                enterKeyHint="done"
                aria-describedby={mode === 'register' ? 'auth-password-hint' : undefined}
                aria-invalid={errorMsg ? 'true' : undefined}
                required
              />
              <button
                type="button"
                className="icon-btn"
                aria-pressed={showPassword}
                aria-label={showPassword ? t('authHidePassword') : t('authShowPassword')}
                onClick={() => setShowPassword((s) => !s)}
              >
                {showPassword ? <EyeOff size={16} /> : <Eye size={16} />}
              </button>
            </div>
          </div>

          {mode === 'register' && sessionInfo.has_any_profiles && (
            <fieldset
              style={{
                border: '1px solid var(--border-strong)',
                borderRadius: 'var(--radius-sm)',
                padding: '0.65rem 0.85rem',
                marginBlockEnd: '1rem',
              }}
            >
              <legend style={{ fontWeight: 600, fontSize: '0.85rem', padding: '0 0.35rem' }}>
                {t('authRoleLegend')}
              </legend>
              <div style={{ display: 'flex', gap: '1.25rem', flexWrap: 'wrap' }}>
                <label style={{ display: 'inline-flex', alignItems: 'center', gap: '0.4rem', cursor: 'pointer' }}>
                  <input
                    type="radio"
                    name="role"
                    value="learner"
                    checked={effectiveRole === 'learner'}
                    onChange={() => setRole('learner')}
                  />
                  <span>{t('authRoleLearner')}</span>
                </label>
                <label
                  style={{
                    display: 'inline-flex',
                    alignItems: 'center',
                    gap: '0.4rem',
                    cursor: instructorAllowed ? 'pointer' : 'not-allowed',
                    opacity: instructorAllowed ? 1 : 0.55,
                  }}
                >
                  <input
                    type="radio"
                    name="role"
                    value="instructor"
                    checked={effectiveRole === 'instructor'}
                    disabled={!instructorAllowed}
                    onChange={() => setRole('instructor')}
                  />
                  <span>{t('authRoleInstructor')}</span>
                </label>
              </div>
              {!instructorAllowed && (
                <p className="field-hint" style={{ marginTop: '0.45rem' }}>
                  {lang === 'es'
                    ? 'El registro adicional de instructores requiere INSTRUCTOR_INVITE_CODE en el servidor.'
                    : 'Additional instructor signups require INSTRUCTOR_INVITE_CODE configured on the server.'}
                </p>
              )}
            </fieldset>
          )}

          {mode === 'register' && sessionInfo.has_any_profiles && effectiveRole === 'learner' && (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '0.3rem', marginBlockEnd: '1rem' }}>
              <label htmlFor="auth-cohort-code" style={{ fontWeight: 600, fontSize: '0.88rem' }}>
                {lang === 'es' ? 'Código de cohorte (opcional)' : 'Cohort Code (optional)'}
              </label>
              <p id="auth-cohort-code-hint" className="field-hint">
                {lang === 'es'
                  ? 'Ingresa el código entregado por tu docente para unirte automáticamente a su curso.'
                  : 'Enter the code provided by your instructor to join their course automatically.'}
              </p>
              <input
                id="auth-cohort-code"
                name="cohort_code"
                type="text"
                className="input-field"
                value={cohortCode}
                onChange={(e) => setCohortCode(e.target.value)}
                maxLength={32}
                autoCapitalize="characters"
                spellCheck={false}
                aria-describedby="auth-cohort-code-hint"
              />
            </div>
          )}

          {mode === 'register' &&
            sessionInfo.has_any_profiles &&
            effectiveRole === 'instructor' &&
            instructorAllowed &&
            sessionInfo.instructor_code_required && (
              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.3rem', marginBlockEnd: '1rem' }}>
                <label htmlFor="auth-invite-code" style={{ fontWeight: 600, fontSize: '0.88rem' }}>
                  {t('authInviteCodeLabel')} *
                </label>
                <input
                  id="auth-invite-code"
                  name="invite_code"
                  type="password"
                  className="input-field"
                  value={inviteCode}
                  onChange={(e) => setInviteCode(e.target.value)}
                  autoComplete="off"
                  enterKeyHint="done"
                  required
                />
              </div>
            )}

          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: '0.75rem', flexWrap: 'wrap' }}>
            <button type="submit" className="btn-primary" disabled={busy}>
              {mode === 'login' ? <LogIn size={16} /> : <UserPlus size={16} />}
              {busy
                ? lang === 'es'
                  ? 'Procesando...'
                  : 'Submitting...'
                : mode === 'login'
                  ? t('authSignInBtn')
                  : t('authRegisterBtn')}
            </button>

            <button
              type="button"
              className="btn-secondary"
              style={{ fontSize: '0.84rem' }}
              onClick={() => switchMode(mode === 'login' ? 'register' : 'login')}
            >
              {mode === 'login' ? t('authSwitchToRegister') : t('authSwitchToLogin')}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};
