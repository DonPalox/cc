import React, { useEffect, useState } from 'react';
import {
  AlertTriangle,
  ArrowRightLeft,
  CheckCircle2,
  Copy,
  Download,
  Play,
  Terminal,
  Wrench,
} from 'lucide-react';
import { api } from '../../api/client';
import { useLanguage } from '../../i18n/LanguageContext';
import type { QmigratePreset, QmigrateResponse } from '../../types';
import { CodeDiffView } from '../Editor/CodeDiffView';
import { QuantumCodeEditor } from '../Editor/QuantumCodeEditor';

export const QmigrateLab: React.FC = () => {
  const { lang, pick } = useLanguage();
  const [presets, setPresets] = useState<QmigratePreset[]>([]);
  const [selectedPresetId, setSelectedPresetId] = useState<string>('legacy_grover');
  const [mode, setMode] = useState<'python' | 'notebook'>('python');
  const [code, setCode] = useState<string>('');
  const [loadingPresets, setLoadingPresets] = useState<boolean>(true);
  const [running, setRunning] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<QmigrateResponse | null>(null);
  const [viewMode, setViewMode] = useState<'diff' | 'migrated'>('diff');
  const [copied, setCopied] = useState<boolean>(false);

  useEffect(() => {
    const ctrl = new AbortController();
    api
      .getQmigratePresets(ctrl.signal)
      .then((res) => {
        setPresets(res.presets);
        const initial =
          res.presets.find((p) => p.id === 'legacy_grover') || res.presets[0];
        if (initial) {
          setSelectedPresetId(initial.id);
          setMode(initial.mode);
          setCode(initial.code);
        }
      })
      .catch((err) => {
        if (!ctrl.signal.aborted) setError(String(err));
      })
      .finally(() => {
        if (!ctrl.signal.aborted) setLoadingPresets(false);
      });
    return () => ctrl.abort();
  }, []);

  const handleSelectPreset = (preset: QmigratePreset) => {
    setSelectedPresetId(preset.id);
    setMode(preset.mode);
    setCode(preset.code);
    setResult(null);
    setError(null);
  };

  const handleMigrate = async (runInSandbox: boolean) => {
    if (!code.trim() || running) return;
    setRunning(true);
    setError(null);
    try {
      const res = await api.runQmigrate({
        code,
        mode,
        run_migrated_in_sandbox: runInSandbox && mode === 'python',
      });
      setResult(res);
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    } finally {
      setRunning(false);
    }
  };

  const handleCopyMigrated = async () => {
    if (!result?.migrated) return;
    try {
      await navigator.clipboard.writeText(result.migrated);
      setCopied(true);
      setTimeout(() => setCopied(false), 1600);
    } catch {
      // Clipboard API unavailable in restricted contexts
    }
  };

  const handleDownloadMigrated = () => {
    if (!result?.migrated) return;
    const isNotebook = result.mode === 'notebook';
    const ext = isNotebook ? 'ipynb' : 'py';
    const mime = isNotebook ? 'application/x-ipynb+json' : 'text/x-python';
    const blob = new Blob([result.migrated], { type: mime });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `${selectedPresetId || 'migrated'}_qiskit2.${ext}`;
    link.click();
    URL.revokeObjectURL(url);
  };

  const activePreset = presets.find((p) => p.id === selectedPresetId) || null;

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
      <div className="card-panel">
        <div
          style={{
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'flex-start',
            flexWrap: 'wrap',
            gap: '0.75rem',
            marginBottom: '0.75rem',
          }}
        >
          <div>
            <h3 style={{ margin: '0 0 0.25rem', display: 'flex', alignItems: 'center', gap: '0.45rem' }}>
              <ArrowRightLeft size={18} />
              {lang === 'es'
                ? 'Laboratorio de Refactorización Qiskit 0.x / 1.x -> 2.x (qmigrate AST/CST)'
                : 'Qiskit 0.x / 1.x -> 2.x Refactoring Lab (qmigrate AST/CST)'}
            </h3>
            <p style={{ margin: 0, color: 'var(--text-muted)', fontSize: '0.9rem' }}>
              {lang === 'es'
                ? 'Transforma scripts o notebooks legacy usando árboles sintácticos LibCST, detecta APIs retiradas que requieren migración manual y valida el resultado en Sandbox Qiskit 2.x.'
                : 'Refactors legacy scripts or .ipynb notebooks using LibCST syntax trees, flags retired APIs requiring manual review, and verifies runnable Python code in the Qiskit 2.x Sandbox.'}
            </p>
          </div>
          <div style={{ display: 'flex', gap: '0.35rem' }}>
            <button
              type="button"
              className={mode === 'python' ? 'btn-primary' : 'btn-secondary'}
              onClick={() => setMode('python')}
            >
              Python (.py)
            </button>
            <button
              type="button"
              className={mode === 'notebook' ? 'btn-primary' : 'btn-secondary'}
              onClick={() => setMode('notebook')}
            >
              Notebook (.ipynb)
            </button>
          </div>
        </div>

        <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.45rem', marginBottom: '0.75rem' }}>
          {loadingPresets ? (
            <span style={{ color: 'var(--text-muted)', fontSize: '0.85rem' }}>
              {lang === 'es' ? 'Cargando ejemplos legacy...' : 'Loading legacy presets...'}
            </span>
          ) : (
            presets.map((preset) => (
              <button
                key={preset.id}
                type="button"
                className={preset.id === selectedPresetId ? 'btn-primary' : 'btn-secondary'}
                onClick={() => handleSelectPreset(preset)}
              >
                {pick(preset.title)}
              </button>
            ))
          )}
        </div>

        {activePreset && (
          <p style={{ margin: '0 0 0.75rem', fontSize: '0.86rem', color: 'var(--text-muted)' }}>
            {pick(activePreset.description)}
          </p>
        )}

        <QuantumCodeEditor
          ariaLabel={lang === 'es' ? 'Código Qiskit legacy de entrada' : 'Legacy Qiskit input editor'}
          value={code}
          onChange={setCode}
          onRun={() => void handleMigrate(false)}
          minHeight={240}
        />

        <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', marginTop: '0.75rem' }}>
          <button
            type="button"
            className="btn-primary"
            onClick={() => void handleMigrate(false)}
            disabled={running || !code.trim()}
          >
            <Wrench size={15} />
            {running
              ? lang === 'es'
                ? 'Migrando...'
                : 'Migrating...'
              : lang === 'es'
                ? 'Migrar a Qiskit 2.x'
                : 'Migrate to Qiskit 2.x'}
          </button>

          {mode === 'python' && (
            <button
              type="button"
              className="btn-secondary"
              onClick={() => void handleMigrate(true)}
              disabled={running || !code.trim()}
            >
              <Play size={15} />
              {lang === 'es'
                ? 'Migrar y Verificar en Sandbox'
                : 'Migrate & Run in Sandbox'}
            </button>
          )}

          {result && (
            <>
              <button
                type="button"
                className="btn-secondary"
                onClick={handleDownloadMigrated}
              >
                <Download size={14} />
                {result.mode === 'notebook'
                  ? lang === 'es'
                    ? 'Descargar .ipynb migrado'
                    : 'Download Migrated .ipynb'
                  : lang === 'es'
                    ? 'Descargar .py migrado'
                    : 'Download Migrated .py'}
              </button>
              <button
                type="button"
                className="btn-secondary"
                onClick={() => void handleCopyMigrated()}
              >
                <Copy size={14} />
                {copied
                  ? lang === 'es'
                    ? 'Copiado'
                    : 'Copied'
                  : lang === 'es'
                    ? 'Copiar código migrado'
                    : 'Copy Migrated Code'}
              </button>
            </>
          )}
        </div>

        {error && (
          <div role="alert" style={{ marginTop: '0.75rem', color: 'var(--rose)', fontSize: '0.88rem' }}>
            {error}
          </div>
        )}
      </div>

      {result && (
        <div className="card-panel" style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.5rem' }}>
            <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', alignItems: 'center' }}>
              <span className="impact-pill">
                <CheckCircle2 size={14} />
                {result.changes_count}{' '}
                {lang === 'es' ? 'reglas aplicadas' : 'rules applied'}
              </span>
              <span
                className={result.manual_count > 0 ? 'mini-tag' : 'badge-chip'}
                style={
                  result.manual_count > 0
                    ? { borderColor: 'var(--amber)', color: 'var(--amber)' }
                    : undefined
                }
              >
                <AlertTriangle size={13} />
                {result.manual_count}{' '}
                {lang === 'es' ? 'revisiones manuales' : 'manual checks'}
              </span>
              {result.requires.map((pkg) => (
                <span key={pkg} className="mini-tag">
                  pip: {pkg}
                </span>
              ))}
            </div>

            <div style={{ display: 'flex', gap: '0.35rem' }}>
              <button
                type="button"
                className={viewMode === 'diff' ? 'btn-primary' : 'btn-secondary'}
                onClick={() => setViewMode('diff')}
              >
                Diff
              </button>
              <button
                type="button"
                className={viewMode === 'migrated' ? 'btn-primary' : 'btn-secondary'}
                onClick={() => setViewMode('migrated')}
              >
                {lang === 'es' ? 'Código Qiskit 2.x' : 'Qiskit 2.x Code'}
              </button>
            </div>
          </div>

          {viewMode === 'diff' ? (
            <CodeDiffView
              currentCode={result.original}
              referenceCode={result.migrated}
              headerLabel={
                lang === 'es'
                  ? 'Legacy Qiskit (−) vs. Qiskit 2.x (+)'
                  : 'Legacy Qiskit (−) vs. Qiskit 2.x (+)'
              }
            />
          ) : (
            <pre className="code-block" style={{ margin: 0, maxHeight: 360, overflow: 'auto' }}>
              {result.migrated}
            </pre>
          )}

          {result.findings.length > 0 && (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '0.4rem' }}>
              <strong style={{ fontSize: '0.88rem' }}>
                {lang === 'es' ? 'Diagnóstico de reglas LibCST' : 'LibCST Rule Findings'}
              </strong>
              {result.findings.map((f, idx) => (
                <div
                  key={`${f.rule}-${idx}`}
                  style={{
                    display: 'flex',
                    gap: '0.55rem',
                    alignItems: 'baseline',
                    padding: '0.45rem 0.65rem',
                    borderRadius: 'var(--radius-sm)',
                    background: 'var(--surface-alt)',
                    fontSize: '0.84rem',
                  }}
                >
                  <span
                    className="mini-tag"
                    style={{
                      borderColor: f.kind === 'manual' ? 'var(--amber)' : 'var(--emerald)',
                      color: f.kind === 'manual' ? 'var(--amber)' : 'var(--emerald)',
                    }}
                  >
                    {f.kind}
                  </span>
                  <code>{f.rule}</code>
                  <span style={{ color: 'var(--text-muted)', fontSize: '0.78rem' }}>{f.location}</span>
                  <span>{f.message}</span>
                </div>
              ))}
            </div>
          )}

          {result.sandbox_result && (
            <div
              style={{
                borderTop: '1px solid var(--border)',
                paddingTop: '0.75rem',
                display: 'flex',
                flexDirection: 'column',
                gap: '0.45rem',
              }}
            >
              <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', flexWrap: 'wrap' }}>
                <Terminal size={15} />
                <strong style={{ fontSize: '0.88rem' }}>
                  {lang === 'es' ? 'Ejecución Sandbox Qiskit 2.x' : 'Qiskit 2.x Sandbox Verification'}
                </strong>
                <span
                  className="mini-tag"
                  style={{
                    color: result.sandbox_result.success ? 'var(--emerald)' : 'var(--rose)',
                    borderColor: result.sandbox_result.success ? 'var(--emerald)' : 'var(--rose)',
                  }}
                >
                  {result.sandbox_result.success ? 'OK' : 'ERROR'} · {result.sandbox_result.execution_ms} ms
                </span>
              </div>
              {result.sandbox_result.stdout && (
                <pre className="code-block" style={{ margin: 0 }}>
                  {result.sandbox_result.stdout}
                </pre>
              )}
              {result.sandbox_result.stderr && (
                <pre className="code-block" style={{ margin: 0, color: 'var(--rose)' }}>
                  {result.sandbox_result.stderr}
                </pre>
              )}
            </div>
          )}
        </div>
      )}
    </div>
  );
};
