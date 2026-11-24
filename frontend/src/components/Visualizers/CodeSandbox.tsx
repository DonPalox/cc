import React, { useEffect, useRef, useState } from 'react';
import { BarChart3, Play } from 'lucide-react';
import { api } from '../../api/client';
import { useLanguage } from '../../i18n/LanguageContext';
import type { SandboxChartData, SandboxTemplate } from '../../types';
import { QuantumCodeEditor } from '../Editor/QuantumCodeEditor';

interface CodeSandboxProps {
  initialTemplateId?: string | null;
  initialCode?: string | null;
  initialCodeSource?: string | null;
  onStateChange?: (state: {
    success: boolean;
    stdout: string;
    hasChart: boolean;
    numQubits: number | null;
    depth: number | null;
    runCount: number;
  }) => void;
}

export const CodeSandbox: React.FC<CodeSandboxProps> = ({
  initialTemplateId,
  initialCode,
  initialCodeSource,
  onStateChange,
}) => {
  const { lang, pick, t } = useLanguage();
  const [templates, setTemplates] = useState<SandboxTemplate[]>([]);
  const [code, setCode] = useState<string>(initialCode || '');
  const [running, setRunning] = useState<boolean>(false);
  const runCountRef = useRef<number>(0);
  const [output, setOutput] = useState<{
    success: boolean;
    stdout: string;
    stderr: string;
    execution_ms: number;
    circuit_summary: {
      num_qubits: number;
      depth: number;
      ascii_diagram: string;
      openqasm3: string;
    } | null;
    chart_data: SandboxChartData | null;
  } | null>(null);

  useEffect(() => {
    api.getPresets().then((res) => {
      setTemplates(res.sandbox);
      if (initialCode) {
        setCode(initialCode);
        return;
      }
      const chosen =
        res.sandbox.find((s) => s.id === initialTemplateId) || res.sandbox[0];
      if (chosen) setCode(chosen.code);
    });
  }, [initialTemplateId, initialCode]);

  const handleRun = async () => {
    if (!code.trim()) return;
    setRunning(true);
    try {
      const res = await api.runSandbox(code);
      setOutput(res);
      runCountRef.current += 1;
      onStateChange?.({
        success: res.success,
        stdout: res.stdout,
        hasChart: Boolean(res.chart_data && res.chart_data.items.length > 0),
        numQubits: res.circuit_summary?.num_qubits ?? null,
        depth: res.circuit_summary?.depth ?? null,
        runCount: runCountRef.current,
      });
    } catch (err) {
      setOutput({
        success: false,
        stdout: '',
        stderr: String(err),
        execution_ms: 0,
        circuit_summary: null,
        chart_data: null,
      });
    } finally {
      setRunning(false);
    }
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
      <div style={{ display: 'flex', gap: '0.45rem', flexWrap: 'wrap', alignItems: 'center' }}>
        <strong>{lang === 'es' ? 'Plantillas Qiskit 2.x:' : 'Qiskit 2.x Templates:'}</strong>
        {initialCodeSource && initialCode && (
          <span className="impact-pill">
            {lang === 'es' ? `Lección: ${initialCodeSource}` : `Lesson: ${initialCodeSource}`}
          </span>
        )}
        {templates.map((tpl) => (
          <button
            key={tpl.id}
            type="button"
            className="gate-btn"
            onClick={() => setCode(tpl.code)}
          >
            {pick(tpl.title)}
          </button>
        ))}
      </div>

      <div className="lab-grid-2">
        <div className="card-panel">
          <span style={{ fontWeight: 700, display: 'block', marginBottom: '0.5rem' }}>
            Python · Qiskit 2.x / Aer / SciPy / Stim / quanta_hw ({lang === 'es' ? 'validado por AST' : 'AST-sandboxed'})
          </span>
          <QuantumCodeEditor
            id="qiskit-sandbox-editor"
            ariaLabel={lang === 'es' ? 'Editor de Sandbox Cuántico Python' : 'Python Quantum Sandbox Editor'}
            value={code}
            onChange={setCode}
            onRun={handleRun}
            minHeight={330}
          />
          <button
            type="button"
            className="btn-primary"
            style={{ marginTop: '0.75rem' }}
            onClick={handleRun}
            disabled={running}
          >
            <Play size={15} />
            {running ? '...' : t('runCodeBtn')}
          </button>
        </div>

        <div className="card-panel" aria-live="polite">
          <h3 style={{ fontSize: '1rem', marginBottom: '0.5rem' }}>
            {lang === 'es' ? 'Salida del Runtime' : 'Runtime Output'}
            {output ? ` (${output.execution_ms} ms)` : ''}
          </h3>
          {output ? (
            <>
              {output.stdout && (
                <pre className="code-block" style={{ borderColor: 'var(--emerald)' }}>
                  {output.stdout}
                </pre>
              )}
              {output.stderr && (
                <pre className="code-block" style={{ borderColor: 'var(--rose)', color: 'var(--rose)' }}>
                  {output.stderr}
                </pre>
              )}
              {output.chart_data && output.chart_data.items.length > 0 && (() => {
                const maxVal = Math.max(...output.chart_data.items.map((x) => x.value), 1e-9);
                return (
                  <figure
                    style={{
                      margin: '0.75rem 0',
                      padding: '0.85rem',
                      borderRadius: 'var(--radius-sm)',
                      border: '1px solid var(--border)',
                      background: 'var(--surface-alt)',
                    }}
                  >
                    <figcaption style={{ fontWeight: 700, fontSize: '0.88rem', marginBottom: '0.6rem', display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
                      <BarChart3 size={15} color="var(--accent)" />
                      {output.chart_data.title}
                    </figcaption>
                    <div
                      role="img"
                      aria-label={`${output.chart_data.title}: ${output.chart_data.items.map((it) => `${it.label} ${it.value}`).join(', ')}`}
                    >
                      {output.chart_data.items.map((item) => {
                        const pct = Math.max(2, (item.value / maxVal) * 100);
                        return (
                          <div key={item.label} className="histogram-row" style={{ gridTemplateColumns: 'minmax(86px, auto) 1fr 105px' }}>
                            <span style={{ overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>{item.label}</span>
                            <div className="bar-track">
                              <div className="bar-ideal" style={{ width: `${pct}%` }} />
                            </div>
                            <span style={{ textAlign: 'right' }}>
                              {Number.isInteger(item.value) ? item.value : item.value.toFixed(4)} ({(item.prob * 100).toFixed(1)}%)
                            </span>
                          </div>
                        );
                      })}
                    </div>
                  </figure>
                );
              })()}
              {output.circuit_summary && (
                <div>
                  <div className="badge-chip" style={{ marginBottom: '0.5rem' }}>
                    qc: {output.circuit_summary.num_qubits} qubits · depth {output.circuit_summary.depth}
                  </div>
                  <pre className="code-block">{output.circuit_summary.ascii_diagram}</pre>
                  {output.circuit_summary.openqasm3 && (
                    <details style={{ marginTop: '0.4rem' }}>
                      <summary style={{ cursor: 'pointer', fontSize: '0.82rem', fontWeight: 600 }}>
                        OpenQASM 3
                      </summary>
                      <pre className="code-block">{output.circuit_summary.openqasm3}</pre>
                    </details>
                  )}
                </div>
              )}
            </>
          ) : (
            <p style={{ color: 'var(--text-muted)' }}>
              {lang === 'es'
                ? 'Pulsa "Ejecutar en Sandbox Qiskit 2.x" para simular tu script en Python real.'
                : 'Click "Run in Qiskit 2.x Sandbox" to execute your script in real Python.'}
            </p>
          )}
        </div>
      </div>
    </div>
  );
};
