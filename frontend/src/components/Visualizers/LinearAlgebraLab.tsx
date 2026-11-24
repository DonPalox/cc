import React, { useEffect, useRef, useState } from 'react';
import { api } from '../../api/client';
import { useLanguage } from '../../i18n/LanguageContext';
import type { ComplexEntry, LinearAlgebraPreset } from '../../types';

interface LinearAlgebraLabProps {
  initialPresetId?: string | null;
  onStateChange?: (state: { result: Record<string, any> | null; presetId: string | null }) => void;
}

function fmtComplex(c: { re: number; im: number }): string {
  const sign = c.im >= 0 ? '+' : '−';
  return `${c.re.toFixed(3)} ${sign} ${Math.abs(c.im).toFixed(3)}i`;
}

export const LinearAlgebraLab: React.FC<LinearAlgebraLabProps> = React.memo(({ initialPresetId, onStateChange }) => {
  const { lang, pick, t } = useLanguage();
  const [presets, setPresets] = useState<LinearAlgebraPreset[]>([]);
  const [activePresetId, setActivePresetId] = useState<string | null>(initialPresetId ?? null);
  const [v1, setV1] = useState<ComplexEntry[]>([
    { re: 0.707107, im: 0 },
    { re: 0.707107, im: 0 },
  ]);
  const [v2, setV2] = useState<ComplexEntry[]>([
    { re: 0, im: 0 },
    { re: 1, im: 0 },
  ]);
  const [matrix, setMatrix] = useState<ComplexEntry[][]>([
    [{ re: 0.707107, im: 0 }, { re: 0.707107, im: 0 }],
    [{ re: 0.707107, im: 0 }, { re: -0.707107, im: 0 }],
  ]);
  const [result, setResult] = useState<Record<string, any> | null>(null);
  const [error, setError] = useState<string>('');
  const [loading, setLoading] = useState<boolean>(false);
  const analysisAbortRef = useRef<AbortController | null>(null);

  useEffect(() => {
    const controller = new AbortController();
    api
      .getPresets(controller.signal)
      .then((data) => {
        if (controller.signal.aborted) return;
        setPresets(data.linear_algebra);
        const chosen =
          data.linear_algebra.find((p) => p.id === initialPresetId) || data.linear_algebra[0];
        if (chosen) {
          setActivePresetId(chosen.id);
          setV1(chosen.v1);
          setV2(chosen.v2);
          setMatrix(chosen.matrix);
          runAnalysis(chosen.v1, chosen.v2, chosen.matrix, chosen.id);
        }
      })
      .catch((err) => {
        if (controller.signal.aborted || (err as { name?: string })?.name === 'AbortError') return;
        setError(String(err));
      });
    return () => {
      controller.abort();
      analysisAbortRef.current?.abort();
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [initialPresetId]);

  const runAnalysis = async (
    nextV1 = v1,
    nextV2 = v2,
    nextMat = matrix,
    presetOverride?: string | null,
  ) => {
    analysisAbortRef.current?.abort();
    const controller = new AbortController();
    analysisAbortRef.current = controller;
    setLoading(true);
    setError('');
    try {
      const res = await api.analyzeLinearAlgebra(
        { v1: nextV1, v2: nextV2, matrix: nextMat },
        controller.signal,
      );
      if (controller.signal.aborted) return;
      setResult(res);
      onStateChange?.({
        result: res,
        presetId: presetOverride !== undefined ? presetOverride : activePresetId,
      });
    } catch (err) {
      if (controller.signal.aborted || (err as { name?: string })?.name === 'AbortError') return;
      setError(String(err));
    } finally {
      if (!controller.signal.aborted) {
        setLoading(false);
      }
    }
  };

  const loadPreset = (preset: LinearAlgebraPreset) => {
    setActivePresetId(preset.id);
    setV1(preset.v1);
    setV2(preset.v2);
    setMatrix(preset.matrix);
    runAnalysis(preset.v1, preset.v2, preset.matrix, preset.id);
  };

  const updateVec = (
    setter: React.Dispatch<React.SetStateAction<ComplexEntry[]>>,
    idx: number,
    field: 're' | 'im',
    e: React.ChangeEvent<HTMLInputElement>,
  ) => {
    if (e.target.validity?.badInput) return;
    const num = e.target.value === '' ? 0 : Number(e.target.value);
    if (!Number.isFinite(num)) return;
    setter((prev) => prev.map((item, i) => (i === idx ? { ...item, [field]: num } : item)));
  };

  const updateMat = (
    r: number,
    c: number,
    field: 're' | 'im',
    e: React.ChangeEvent<HTMLInputElement>,
  ) => {
    if (e.target.validity?.badInput) return;
    const num = e.target.value === '' ? 0 : Number(e.target.value);
    if (!Number.isFinite(num)) return;
    setMatrix((prev) =>
      prev.map((row, ri) =>
        ri === r ? row.map((cell, ci) => (ci === c ? { ...cell, [field]: num } : cell)) : row,
      ),
    );
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
      <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', alignItems: 'center' }}>
        <strong>{lang === 'es' ? 'Presets:' : 'Presets:'}</strong>
        {presets.map((p) => (
          <button
            key={p.id}
            type="button"
            className="gate-btn"
            onClick={() => loadPreset(p)}
          >
            {pick(p.title)}
          </button>
        ))}
      </div>

      <div className="lab-grid-2">
        <div className="card-panel">
          <h3 style={{ fontSize: '1rem', marginBottom: '0.75rem' }}>
            {lang === 'es' ? 'Vectores |v₁⟩ y |v₂⟩ ∈ ℂ²' : 'Vectors |v₁⟩ and |v₂⟩ ∈ ℂ²'}
          </h3>
          {[
            { label: '|v₁⟩', vec: v1, setter: setV1 },
            { label: '|v₂⟩', vec: v2, setter: setV2 },
          ].map(({ label, vec, setter }) => (
            <div key={label} style={{ marginBottom: '0.9rem' }}>
              <div style={{ fontWeight: 700, marginBottom: '0.35rem', fontFamily: 'var(--font-mono)' }}>
                {label}
              </div>
              {vec.map((entry, idx) => (
                <div
                  key={idx}
                  style={{ display: 'flex', gap: '0.45rem', alignItems: 'center', marginBottom: '0.35rem' }}
                >
                  <span style={{ fontFamily: 'var(--font-mono)', width: '38px' }}>|{idx}⟩:</span>
                  <input
                    type="number"
                    step="0.1"
                    className="input-field"
                    style={{ minWidth: '80px', width: '96px', padding: '0.35rem 0.5rem' }}
                    aria-label={`${label} component ${idx} real`}
                    value={entry.re}
                    onChange={(e) => updateVec(setter, idx, 're', e)}
                  />
                  <span>+</span>
                  <input
                    type="number"
                    step="0.1"
                    className="input-field"
                    style={{ minWidth: '80px', width: '96px', padding: '0.35rem 0.5rem' }}
                    aria-label={`${label} component ${idx} imaginary`}
                    value={entry.im}
                    onChange={(e) => updateVec(setter, idx, 'im', e)}
                  />
                  <span>i</span>
                </div>
              ))}
            </div>
          ))}

          <h3 style={{ fontSize: '1rem', margin: '1rem 0 0.5rem' }}>
            {lang === 'es'
              ? `Operador Matricial M (${matrix.length}×${matrix.length})`
              : `Matrix Operator M (${matrix.length}×${matrix.length})`}
          </h3>
          <div style={{ overflowX: 'auto' }}>
            {matrix.map((row, rIdx) => (
              <div key={rIdx} style={{ display: 'flex', gap: '0.4rem', marginBottom: '0.35rem' }}>
                {row.map((cell, cIdx) => (
                  <div
                    key={cIdx}
                    style={{
                      display: 'flex',
                      alignItems: 'center',
                      gap: '2px',
                      padding: '0.2rem 0.35rem',
                      borderRadius: '6px',
                      background: 'var(--surface-alt)',
                      border: '1px solid var(--border)',
                    }}
                  >
                    <input
                      type="number"
                      step="0.1"
                      style={{ width: '58px', background: 'transparent', border: 'none', fontFamily: 'var(--font-mono)', fontSize: '0.8rem' }}
                      aria-label={`Matrix row ${rIdx} col ${cIdx} real`}
                      value={cell.re}
                      onChange={(e) => updateMat(rIdx, cIdx, 're', e)}
                    />
                    <span style={{ fontSize: '0.75rem' }}>+</span>
                    <input
                      type="number"
                      step="0.1"
                      style={{ width: '52px', background: 'transparent', border: 'none', fontFamily: 'var(--font-mono)', fontSize: '0.8rem' }}
                      aria-label={`Matrix row ${rIdx} col ${cIdx} imag`}
                      value={cell.im}
                      onChange={(e) => updateMat(rIdx, cIdx, 'im', e)}
                    />
                    <span style={{ fontSize: '0.75rem' }}>i</span>
                  </div>
                ))}
              </div>
            ))}
          </div>

          <button
            type="button"
            className="btn-primary"
            style={{ marginTop: '0.9rem' }}
            onClick={() => runAnalysis()}
            disabled={loading}
          >
            {t('analyzeMatrixBtn')}
          </button>
          {error && <p style={{ color: 'var(--rose)', marginTop: '0.5rem' }}>{error}</p>}
        </div>

        <div className="card-panel">
          <h3 style={{ fontSize: '1rem', marginBottom: '0.75rem' }}>
            {lang === 'es' ? 'Diagnóstico Espectral y Dirac' : 'Dirac & Spectral Diagnostics'}
          </h3>
          {result ? (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem', fontSize: '0.9rem' }}>
              <div>
                <strong>{lang === 'es' ? 'Producto Interno ⟨v₁|v₂⟩:' : 'Inner Product ⟨v₁|v₂⟩:'}</strong>{' '}
                <code>{fmtComplex(result.inner_product)}</code>
              </div>
              <div>
                <strong>{lang === 'es' ? 'Solapamiento |⟨v₁|v₂⟩|²:' : 'Overlap |⟨v₁|v₂⟩|²:'}</strong>{' '}
                <code>{result.overlap_probability}</code>{' '}
                {result.is_orthogonal && (
                  <span className="badge-chip" style={{ marginLeft: '0.4rem' }}>
                    {lang === 'es' ? 'Ortogonales' : 'Orthogonal'}
                  </span>
                )}
              </div>
              <div>
                <strong>{lang === 'es' ? 'Producto Tensorial |v₁⟩ ⊗ |v₂⟩:' : 'Tensor Product |v₁⟩ ⊗ |v₂⟩:'}</strong>
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.4rem', marginTop: '0.35rem' }}>
                  {result.tensor_product.map((c: any, idx: number) => (
                    <span key={idx} className="mini-tag" style={{ fontFamily: 'var(--font-mono)' }}>
                      |{idx.toString(2).padStart(2, '0')}⟩: {fmtComplex(c)}
                    </span>
                  ))}
                </div>
              </div>

              {result.matrix_analysis && (
                <div
                  style={{
                    marginTop: '0.5rem',
                    paddingTop: '0.75rem',
                    borderTop: '1px solid var(--border)',
                    display: 'flex',
                    flexDirection: 'column',
                    gap: '0.5rem',
                  }}
                >
                  <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
                    <span className="badge-chip">
                      {lang === 'es' ? 'Unitaria (U†U=I):' : 'Unitary (U†U=I):'}{' '}
                      {result.matrix_analysis.is_unitary ? 'YES ✓' : 'NO ✗'}
                    </span>
                    <span className="badge-chip">
                      {lang === 'es' ? 'Hermítica (M†=M):' : 'Hermitian (M†=M):'}{' '}
                      {result.matrix_analysis.is_hermitian ? 'YES ✓' : 'NO ✗'}
                    </span>
                  </div>
                  <div>
                    <strong>{lang === 'es' ? 'Traza / Determinante:' : 'Trace / Determinant:'}</strong>{' '}
                    <code>Tr = {fmtComplex(result.matrix_analysis.trace)}</code> ·{' '}
                    <code>det = {fmtComplex(result.matrix_analysis.determinant)}</code>
                  </div>
                  <div>
                    <strong>{lang === 'es' ? 'Autovalores:' : 'Eigenvalues:'}</strong>
                    <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.35rem', marginTop: '0.3rem' }}>
                      {result.matrix_analysis.eigenvalues.map((ev: any, idx: number) => (
                        <code key={idx} className="mini-tag">
                          λ{idx}: {fmtComplex(ev)}
                        </code>
                      ))}
                    </div>
                  </div>
                  {result.matrix_analysis.applied_to_v1 && (
                    <div>
                      <strong>M |ψ⟩:</strong>
                      <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.35rem', marginTop: '0.3rem' }}>
                        {result.matrix_analysis.applied_to_v1.map((val: any, idx: number) => (
                          <code key={idx} className="mini-tag">
                            [{idx}]: {fmtComplex(val)}
                          </code>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              )}
            </div>
          ) : (
            <p style={{ color: 'var(--text-muted)' }}>...</p>
          )}
        </div>
      </div>
    </div>
  );
});
