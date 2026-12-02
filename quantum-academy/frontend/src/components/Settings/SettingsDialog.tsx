import React, { useEffect, useRef, useState } from 'react';
import { Download, KeyRound, Lock, Monitor, Moon, Sparkles, Sun, Upload, Users, X } from 'lucide-react';
import { api } from '../../api/client';
import { useLanguage } from '../../i18n/LanguageContext';
import type { AiConfigStatus, ThemePreference } from '../../types';
import { hydratePedagogyFromServer } from '../../utils/pedagogyStore';

interface BeforeInstallPromptEvent extends Event {
  prompt: () => Promise<void>;
  userChoice: Promise<{ outcome: 'accepted' | 'dismissed' }>;
}

interface SettingsDialogProps {
  open: boolean;
  onClose: () => void;
  theme: ThemePreference;
  onChangeTheme: (pref: ThemePreference) => void;
  userId?: string;
  authMode?: 'local' | 'profiles';
  onDataImported: (mode?: 'merge' | 'replace') => void;
  isInstructor?: boolean;
  onOpenInstructor?: () => void;
}

export const SettingsDialog: React.FC<SettingsDialogProps> = ({
  open,
  onClose,
  theme,
  onChangeTheme,
  userId,
  authMode,
  onDataImported,
  isInstructor = false,
  onOpenInstructor,
}) => {
  const dialogRef = useRef<HTMLDialogElement | null>(null);
  const fileInputRef = useRef<HTMLInputElement | null>(null);
  const { lang, setLang, t } = useLanguage();
  const [statusMsg, setStatusMsg] = useState<{ ok: boolean; msg: string } | null>(null);
  const [aiConfig, setAiConfig] = useState<AiConfigStatus | null>(null);
  const [geminiInput, setGeminiInput] = useState<string>('');
  const [openaiInput, setOpenaiInput] = useState<string>('');
  const [aiFeedback, setAiFeedback] = useState<{ ok: boolean; msg: string } | null>(null);
  const [aiBusy, setAiBusy] = useState<boolean>(false);
  const [currentPw, setCurrentPw] = useState<string>('');
  const [newPw, setNewPw] = useState<string>('');
  const [confirmPw, setConfirmPw] = useState<string>('');
  const [pwBusy, setPwBusy] = useState<boolean>(false);
  const [pwStatus, setPwStatus] = useState<{ ok: boolean; msg: string } | null>(null);
  const [systemDark, setSystemDark] = useState<boolean>(() =>
    window.matchMedia('(prefers-color-scheme: dark)').matches,
  );
  const supportsWebInstall =
    typeof window !== 'undefined' &&
    typeof (Navigator.prototype as unknown as { install?: () => Promise<void> }).install ===
      'function';
  const [deferredInstallPrompt, setDeferredInstallPrompt] =
    useState<BeforeInstallPromptEvent | null>(null);
  const [installDone, setInstallDone] = useState<boolean>(false);
  const [installBusy, setInstallBusy] = useState<boolean>(false);
  const [installStatus, setInstallStatus] = useState<string>('');

  useEffect(() => {
    const mq = window.matchMedia('(prefers-color-scheme: dark)');
    const onChange = (e: MediaQueryListEvent) => setSystemDark(e.matches);
    mq.addEventListener('change', onChange);
    return () => mq.removeEventListener('change', onChange);
  }, []);

  useEffect(() => {
    const onBeforeInstall = (e: Event) => {
      e.preventDefault();
      setDeferredInstallPrompt(e as BeforeInstallPromptEvent);
    };
    window.addEventListener('beforeinstallprompt', onBeforeInstall);
    return () => window.removeEventListener('beforeinstallprompt', onBeforeInstall);
  }, []);

  const showInstallControl = !installDone && (supportsWebInstall || deferredInstallPrompt !== null);

  const handleInstallApp = async () => {
    if (installBusy) return;
    setInstallBusy(true);
    setInstallStatus('');
    try {
      if (supportsWebInstall) {
        const navInstall = (navigator as unknown as { install: () => Promise<void> }).install;
        await navInstall.call(navigator);
        setInstallStatus(t('pwaInstallSuccess'));
        setInstallDone(true);
      } else if (deferredInstallPrompt) {
        const promptEvent = deferredInstallPrompt;
        setDeferredInstallPrompt(null);
        await promptEvent.prompt();
        const { outcome } = await promptEvent.userChoice;
        if (outcome === 'accepted') {
          setInstallStatus(t('pwaInstallSuccess'));
          setInstallDone(true);
        } else {
          setInstallStatus(t('pwaInstallAborted'));
        }
      }
    } catch (err) {
      if ((err as { name?: string })?.name === 'AbortError') {
        setInstallStatus(t('pwaInstallAborted'));
      } else {
        setInstallStatus(t('pwaInstallError'));
      }
    } finally {
      setInstallBusy(false);
    }
  };

  useEffect(() => {
    const el = dialogRef.current;
    if (!el) return;
    if (open && !el.open) {
      el.showModal();
      if (isInstructor) {
        api.getAiConfig().then(setAiConfig).catch(() => {});
      }
    } else if (!open && el.open) {
      el.close();
    }
  }, [open, isInstructor]);

  const handleSaveAiKeys = async () => {
    setAiBusy(true);
    setAiFeedback(null);
    try {
      const updated = await api.updateAiConfig({
        gemini_api_key: geminiInput.trim() || undefined,
        openai_api_key: openaiInput.trim() || undefined,
      });
      setAiConfig(updated);
      setGeminiInput('');
      setOpenaiInput('');
      setAiFeedback({
        ok: true,
        msg:
          lang === 'es'
            ? `Configuración guardada (.env). Proveedor activo: ${updated.ai_provider || 'determinista $0'}`
            : `Saved to .env. Active provider: ${updated.ai_provider || 'deterministic $0'}`,
      });
    } catch (err) {
      setAiFeedback({ ok: false, msg: String(err) });
    } finally {
      setAiBusy(false);
    }
  };

  const handleClearKey = async (which: 'gemini' | 'openai') => {
    setAiBusy(true);
    setAiFeedback(null);
    try {
      const updated = await api.updateAiConfig({
        clear_gemini: which === 'gemini',
        clear_openai: which === 'openai',
      });
      setAiConfig(updated);
      setAiFeedback({
        ok: true,
        msg: lang === 'es' ? `Clave ${which} eliminada.` : `${which} key cleared.`,
      });
    } catch (err) {
      setAiFeedback({ ok: false, msg: err instanceof Error ? err.message : String(err) });
    } finally {
      setAiBusy(false);
    }
  };

  const handleTestAi = async (provider?: 'gemini' | 'openai') => {
    setAiBusy(true);
    setAiFeedback(null);
    try {
      const chosenKey =
        provider === 'gemini'
          ? geminiInput.trim() || undefined
          : provider === 'openai'
            ? openaiInput.trim() || undefined
            : geminiInput.trim() || openaiInput.trim() || undefined;
      const res = await api.testAiConfig({
        provider:
          provider ||
          (geminiInput.trim() ? 'gemini' : openaiInput.trim() ? 'openai' : undefined),
        api_key: chosenKey,
      });
      setAiFeedback({ ok: res.ok, msg: res.message });
    } catch (err) {
      setAiFeedback({ ok: false, msg: String(err) });
    } finally {
      setAiBusy(false);
    }
  };

  const handleDialogClose = () => {
    const el = dialogRef.current;
    if (el) {
      el.returnValue = '';
    }
    onClose();
  };

  const handleExport = async () => {
    try {
      const snap = await api.exportSnapshot();
      const blob = new Blob([JSON.stringify(snap, null, 2)], { type: 'application/json' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `quanta-atlas-backup-${new Date().toISOString().slice(0, 10)}.json`;
      a.click();
      URL.revokeObjectURL(url);
      setStatusMsg({
        ok: true,
        msg: lang === 'es' ? 'Respaldo exportado correctamente.' : 'Backup exported successfully.',
      });
    } catch (err) {
      setStatusMsg({ ok: false, msg: err instanceof Error ? err.message : String(err) });
    }
  };

  const handleImportFile = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    try {
      const raw = JSON.parse(await file.text());
      const res = await api.importSnapshot(raw, 'merge');
      if (userId !== undefined && String(userId).trim() !== '') {
        await hydratePedagogyFromServer(userId, 'merge');
      }
      setStatusMsg({
        ok: true,
        msg:
          lang === 'es'
            ? `Importado (merge): ${JSON.stringify(res.imported)}`
            : `Imported (merge): ${JSON.stringify(res.imported)}`,
      });
      onDataImported('merge');
    } catch (err) {
      setStatusMsg({ ok: false, msg: err instanceof Error ? err.message : String(err) });
    } finally {
      e.target.value = '';
    }
  };

  const handleChangePassword = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    if (pwBusy) return;
    setPwStatus(null);
    if (newPw.length < 4) {
      setPwStatus({
        ok: false,
        msg: lang === 'es' ? 'La nueva contraseña debe tener al menos 4 caracteres.' : 'New password must be at least 4 characters.',
      });
      return;
    }
    if (newPw !== confirmPw) {
      setPwStatus({
        ok: false,
        msg: lang === 'es' ? 'Las contraseñas nuevas no coinciden.' : 'New passwords do not match.',
      });
      return;
    }
    setPwBusy(true);
    try {
      await api.changePassword({ current_password: currentPw, new_password: newPw });
      setCurrentPw('');
      setNewPw('');
      setConfirmPw('');
      setPwStatus({
        ok: true,
        msg: lang === 'es' ? 'Contraseña actualizada correctamente.' : 'Password updated successfully.',
      });
    } catch (err) {
      setPwStatus({ ok: false, msg: err instanceof Error ? err.message : String(err) });
    } finally {
      setPwBusy(false);
    }
  };

  return (
    <dialog
      ref={dialogRef}
      className="app-dialog"
      aria-labelledby="settings-dialog-title"
      onClose={handleDialogClose}
    >
      <div className="dialog-header">
        <h2 id="settings-dialog-title" style={{ margin: 0, fontSize: '1.15rem' }}>
          {t('settingsTitle')}
        </h2>
        <button
          type="button"
          className="icon-btn"
          onClick={() => dialogRef.current?.close('close')}
          aria-label={t('closeBtn')}
        >
          <X size={16} />
        </button>
      </div>

      <div className="dialog-body">
        <section>
          <h3 style={{ fontSize: '0.95rem', marginBottom: '0.5rem' }}>{t('themeLabel')}</h3>
          <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
            <button
              type="button"
              className={theme === 'system' ? 'btn-primary' : 'btn-secondary'}
              onClick={() => onChangeTheme('system')}
            >
              <Monitor size={15} />
              {t('themeSystem')} ({systemDark ? t('themeDark') : t('themeLight')})
            </button>
            <button
              type="button"
              className={theme === 'light' ? 'btn-primary' : 'btn-secondary'}
              onClick={() => onChangeTheme('light')}
            >
              <Sun size={15} />
              {t('themeLight')}
            </button>
            <button
              type="button"
              className={theme === 'dark' ? 'btn-primary' : 'btn-secondary'}
              onClick={() => onChangeTheme('dark')}
            >
              <Moon size={15} />
              {t('themeDark')}
            </button>
          </div>
        </section>

        <section>
          <h3 style={{ fontSize: '0.95rem', marginBottom: '0.5rem' }}>{t('languageLabel')}</h3>
          <div style={{ display: 'flex', gap: '0.5rem' }}>
            <button
              type="button"
              className={lang === 'es' ? 'btn-primary' : 'btn-secondary'}
              onClick={() => setLang('es')}
            >
              Español
            </button>
            <button
              type="button"
              className={lang === 'en' ? 'btn-primary' : 'btn-secondary'}
              onClick={() => setLang('en')}
            >
              English
            </button>
          </div>
        </section>

        <section>
          <h3 style={{ fontSize: '0.95rem', marginBottom: '0.5rem' }}>{t('backupTitle')}</h3>
          <div style={{ display: 'flex', gap: '0.65rem', flexWrap: 'wrap' }}>
            <button type="button" className="btn-secondary" onClick={handleExport}>
              <Download size={15} />
              {t('exportJsonBtn')}
            </button>
            <button
              type="button"
              className="btn-secondary"
              onClick={() => fileInputRef.current?.click()}
            >
              <Upload size={15} />
              {t('importJsonBtn')}
            </button>
            <input
              ref={fileInputRef}
              type="file"
              accept="application/json"
              hidden
              onChange={handleImportFile}
            />
          </div>
          {statusMsg && (
            <p
              role={statusMsg.ok ? 'status' : 'alert'}
              style={{
                fontSize: '0.84rem',
                color: statusMsg.ok ? 'var(--emerald)' : 'var(--rose)',
                marginTop: '0.5rem',
              }}
            >
              {statusMsg.msg}
            </p>
          )}
        </section>

        {isInstructor && (
        <section>
          <h3 style={{ fontSize: '0.95rem', marginBottom: '0.35rem', display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
            <Sparkles size={15} color="var(--accent)" />
            {t('aiConfigTitle')}
          </h3>
          <p style={{ margin: '0 0 0.65rem', fontSize: '0.82rem', color: 'var(--text-muted)' }}>
            {t('aiConfigDesc')}
          </p>
          {aiConfig && (
            <div style={{ display: 'flex', gap: '0.4rem', flexWrap: 'wrap', marginBottom: '0.6rem', fontSize: '0.78rem' }}>
              <span className="badge-chip">
                Provider: {aiConfig.ai_provider || 'deterministic ($0)'}
              </span>
              {aiConfig.gemini_configured && (
                <span className="impact-pill">Gemini {aiConfig.gemini_preview}</span>
              )}
              {aiConfig.openai_configured && (
                <span className="impact-pill">OpenAI {aiConfig.openai_preview}</span>
              )}
            </div>
          )}
          <div style={{ display: 'grid', gap: '0.5rem' }}>
            <div style={{ display: 'flex', gap: '0.4rem', alignItems: 'center' }}>
              <input
                type="password"
                className="input-field"
                style={{ flex: 1, minWidth: '160px', padding: '0.4rem 0.65rem' }}
                placeholder="GEMINI_API_KEY"
                value={geminiInput}
                onChange={(e) => setGeminiInput(e.target.value)}
              />
              {aiConfig?.gemini_configured && (
                <button
                  type="button"
                  className="icon-btn"
                  disabled={aiBusy}
                  onClick={() => handleClearKey('gemini')}
                >
                  {t('aiClearBtn')}
                </button>
              )}
            </div>
            <div style={{ display: 'flex', gap: '0.4rem', alignItems: 'center' }}>
              <input
                type="password"
                className="input-field"
                style={{ flex: 1, minWidth: '160px', padding: '0.4rem 0.65rem' }}
                placeholder="OPENAI_API_KEY"
                value={openaiInput}
                onChange={(e) => setOpenaiInput(e.target.value)}
              />
              {aiConfig?.openai_configured && (
                <button
                  type="button"
                  className="icon-btn"
                  disabled={aiBusy}
                  onClick={() => handleClearKey('openai')}
                >
                  {t('aiClearBtn')}
                </button>
              )}
            </div>
            <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
              <button
                type="button"
                className="btn-secondary"
                disabled={aiBusy || (!geminiInput.trim() && !openaiInput.trim())}
                onClick={handleSaveAiKeys}
              >
                <KeyRound size={14} />
                {t('aiSaveBtn')}
              </button>
              <button
                type="button"
                className="btn-secondary"
                disabled={aiBusy}
                onClick={() => handleTestAi()}
              >
                {t('aiTestBtn')}
              </button>
            </div>
            {aiFeedback && (
              <p
                style={{
                  margin: '0.2rem 0 0',
                  fontSize: '0.82rem',
                  color: aiFeedback.ok ? 'var(--emerald)' : 'var(--rose)',
                }}
              >
                {aiFeedback.msg}
              </p>
            )}
          </div>
        </section>
        )}

        {authMode === 'profiles' && userId && userId !== 'local-default' && (
          <section>
            <h3 style={{ fontSize: '0.95rem', marginBottom: '0.5rem', display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
              <Lock size={15} color="var(--accent)" />
              {lang === 'es' ? 'Seguridad de cuenta · Cambiar contraseña' : 'Account Security · Change Password'}
            </h3>
            <form onSubmit={handleChangePassword} style={{ display: 'grid', gap: '0.6rem' }}>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.25rem' }}>
                <label htmlFor="settings-current-pw" style={{ fontWeight: 600, fontSize: '0.84rem' }}>
                  {lang === 'es' ? 'Contraseña actual' : 'Current password'} *
                </label>
                <input
                  id="settings-current-pw"
                  type="password"
                  className="input-field"
                  value={currentPw}
                  onChange={(e) => setCurrentPw(e.target.value)}
                  autoComplete="current-password"
                  minLength={1}
                  maxLength={128}
                  required
                />
              </div>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.25rem' }}>
                <label htmlFor="settings-new-pw" style={{ fontWeight: 600, fontSize: '0.84rem' }}>
                  {lang === 'es' ? 'Nueva contraseña' : 'New password'} *
                </label>
                <p id="settings-new-pw-hint" className="field-hint">
                  {lang === 'es' ? 'Mínimo 4 caracteres.' : 'At least 4 characters.'}
                </p>
                <input
                  id="settings-new-pw"
                  type="password"
                  className="input-field"
                  value={newPw}
                  onChange={(e) => setNewPw(e.target.value)}
                  autoComplete="new-password"
                  minLength={4}
                  maxLength={128}
                  aria-describedby="settings-new-pw-hint"
                  required
                />
              </div>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.25rem' }}>
                <label htmlFor="settings-confirm-pw" style={{ fontWeight: 600, fontSize: '0.84rem' }}>
                  {lang === 'es' ? 'Confirmar nueva contraseña' : 'Confirm new password'} *
                </label>
                <input
                  id="settings-confirm-pw"
                  type="password"
                  className="input-field"
                  value={confirmPw}
                  onChange={(e) => setConfirmPw(e.target.value)}
                  autoComplete="new-password"
                  minLength={4}
                  maxLength={128}
                  required
                />
              </div>
              <div>
                <button type="submit" className="btn-secondary" disabled={pwBusy}>
                  <Lock size={14} />
                  {pwBusy
                    ? lang === 'es'
                      ? 'Guardando...'
                      : 'Updating...'
                    : lang === 'es'
                      ? 'Actualizar contraseña'
                      : 'Update Password'}
                </button>
              </div>
              {pwStatus && (
                <p
                  role={pwStatus.ok ? 'status' : 'alert'}
                  style={{
                    margin: 0,
                    fontSize: '0.82rem',
                    color: pwStatus.ok ? 'var(--emerald)' : 'var(--rose)',
                  }}
                >
                  {pwStatus.msg}
                </p>
              )}
            </form>
          </section>
        )}

        <section className="callout-box" style={{ margin: 0 }}>
          <strong style={{ display: 'block', marginBottom: '0.25rem' }}>{t('cloudNoteTitle')}</strong>
          <span style={{ fontSize: '0.88rem', color: 'var(--text-muted)', display: 'block' }}>
            {t('cloudNoteBody')}
          </span>
          {isInstructor && onOpenInstructor && (
            <button
              type="button"
              className="btn-secondary"
              style={{ marginTop: '0.65rem', fontSize: '0.84rem' }}
              onClick={() => {
                onClose();
                onOpenInstructor();
              }}
            >
              <Users size={14} />
              {t('openCohortViewBtn')}
            </button>
          )}
        </section>

        {(showInstallControl || installStatus) && (
          <section className="callout-box" style={{ margin: 0 }}>
            <strong style={{ display: 'block', marginBottom: '0.35rem' }}>
              {t('pwaInstallTitle')}
            </strong>
            {showInstallControl && (
              <button
                type="button"
                className="btn-primary"
                aria-disabled={installBusy ? 'true' : undefined}
                onClick={() => void handleInstallApp()}
              >
                {t('pwaInstallBtn')}
              </button>
            )}
            {installStatus && (
              <p role="status" style={{ margin: '0.5rem 0 0', fontSize: '0.84rem', color: 'var(--text-muted)' }}>
                {installStatus}
              </p>
            )}
          </section>
        )}
      </div>

      <div className="dialog-footer">
        <form method="dialog">
          <button type="submit" value="close" className="btn-primary" autoFocus>
            {t('closeBtn')}
          </button>
        </form>
      </div>
    </dialog>
  );
};
