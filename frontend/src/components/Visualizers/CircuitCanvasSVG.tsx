import React, { useEffect, useMemo, useState } from 'react';
import { Trash2, X } from 'lucide-react';
import { useLanguage } from '../../i18n/LanguageContext';
import type { GateSpec } from '../../types';

interface CircuitCanvasSVGProps {
  numQubits: number;
  gates: GateSpec[];
  onAddGate: (gate: GateSpec) => void;
  onRemoveGate: (index: number) => void;
  onClear: () => void;
  activeGateIndex?: number | null;
}

type ToolId =
  | 'h'
  | 'x'
  | 'y'
  | 'z'
  | 's'
  | 't'
  | 'rx'
  | 'ry'
  | 'rz'
  | 'p'
  | 'cx'
  | 'cz'
  | 'swap'
  | 'cp'
  | 'ccx';

const PARAM_GATES = new Set(['rx', 'ry', 'rz', 'p', 'cp', 'crx', 'cry', 'crz']);
const TWO_Q_TOOLS = new Set<ToolId>(['cx', 'cz', 'swap', 'cp']);
const THREE_Q_TOOLS = new Set<ToolId>(['ccx']);

function toolArity(tool: ToolId): 1 | 2 | 3 {
  if (THREE_Q_TOOLS.has(tool)) return 3;
  if (TWO_Q_TOOLS.has(tool)) return 2;
  return 1;
}

function gateLabel(name: string): string {
  const up = name.toUpperCase();
  if (up === 'SDG') return 'S†';
  if (up === 'TDG') return 'T†';
  if (up === 'BARRIER') return '||';
  if (up === 'MEASURE') return 'M';
  return up;
}

function gateFillToken(name: string): string {
  const n = name.toLowerCase();
  if (n === 'h') return 'var(--accent)';
  if (n === 'x' || n === 'y' || n === 'z') return 'var(--violet)';
  if (n === 's' || n === 'sdg' || n === 't' || n === 'tdg' || n === 'p') return 'var(--teal)';
  if (n === 'rx' || n === 'ry' || n === 'rz' || n === 'u') return 'var(--indigo)';
  if (n === 'cx' || n === 'cz' || n === 'cy' || n === 'cp' || n === 'crx' || n === 'cry' || n === 'crz' || n === 'swap' || n === 'ccx') {
    return 'var(--emerald)';
  }
  return 'var(--amber)';
}

export const CircuitCanvasSVG: React.FC<CircuitCanvasSVGProps> = React.memo(({
  numQubits,
  gates,
  onAddGate,
  onRemoveGate,
  onClear,
  activeGateIndex = null,
}) => {
  const { lang } = useLanguage();
  const [activeTool, setActiveTool] = useState<ToolId>('h');
  const [angleRad, setAngleRad] = useState<number>(Number((Math.PI / 2).toFixed(4)));
  const [pendingQubits, setPendingQubits] = useState<number[]>([]);

  useEffect(() => {
    setPendingQubits([]);
    if (numQubits < 2 && (TWO_Q_TOOLS.has(activeTool) || THREE_Q_TOOLS.has(activeTool))) {
      setActiveTool('h');
    } else if (numQubits < 3 && THREE_Q_TOOLS.has(activeTool)) {
      setActiveTool('cx');
    }
  }, [numQubits, activeTool]);

  const effectiveTool: ToolId = useMemo(() => {
    if (numQubits < 2 && toolArity(activeTool) > 1) return 'h';
    if (numQubits < 3 && toolArity(activeTool) === 3) return 'cx';
    return activeTool;
  }, [activeTool, numQubits]);

  const placedGates = useMemo(() => {
    const nextCol = Array<number>(numQubits).fill(0);
    return gates.map((g, idx) => {
      const name = g.name.toLowerCase();
      const targets = g.targets.filter((q) => q >= 0 && q < numQubits);
      const safeTargets = targets.length > 0 ? targets : [0];
      const minQ = name === 'barrier' ? 0 : Math.min(...safeTargets);
      const maxQ = name === 'barrier' ? numQubits - 1 : Math.max(...safeTargets);
      let col = 0;
      for (let q = minQ; q <= maxQ; q++) {
        col = Math.max(col, nextCol[q]);
      }
      for (let q = minQ; q <= maxQ; q++) {
        nextCol[q] = col + 1;
      }
      return { gate: g, idx, col, minQ, maxQ };
    });
  }, [gates, numQubits]);

  const gateCols = placedGates.reduce((acc, item) => Math.max(acc, item.col + 1), 0);
  const totalCols = Math.max(gateCols + 1, 3);

  const LEFT_PAD = 62;
  const RIGHT_PAD = 24;
  const TOP_PAD = 32;
  const ROW_H = 54;
  const COL_W = 58;
  const width = LEFT_PAD + totalCols * COL_W + RIGHT_PAD;
  const height = TOP_PAD + (numQubits - 1) * ROW_H + 34;

  const colCenterX = (col: number) => LEFT_PAD + col * COL_W + COL_W / 2;
  const wireY = (q: number) => TOP_PAD + q * ROW_H;

  const neededArity = toolArity(effectiveTool);
  const needsParam = PARAM_GATES.has(effectiveTool);

  const handleSelectTool = (tool: ToolId) => {
    setActiveTool(tool);
    setPendingQubits([]);
  };

  const handleWireClick = (q: number) => {
    if (neededArity === 1) {
      onAddGate(
        needsParam
          ? { name: effectiveTool, targets: [q], params: [Number(angleRad.toFixed(4))] }
          : { name: effectiveTool, targets: [q] },
      );
      return;
    }

    if (pendingQubits.includes(q)) {
      setPendingQubits((prev) => prev.filter((x) => x !== q));
      return;
    }

    const updated = [...pendingQubits, q];
    if (updated.length >= neededArity) {
      onAddGate(
        needsParam
          ? { name: effectiveTool, targets: updated, params: [Number(angleRad.toFixed(4))] }
          : { name: effectiveTool, targets: updated },
      );
      setPendingQubits([]);
    } else {
      setPendingQubits(updated);
    }
  };

  const promptMessage = useMemo(() => {
    if (neededArity === 1) {
      return lang === 'es'
        ? `Haz clic en "+" sobre cualquier cable para insertar ${effectiveTool.toUpperCase()} · Clic en cualquier compuerta para borrarla.`
        : `Click "+" on any wire to append ${effectiveTool.toUpperCase()} · Click any placed gate to remove it.`;
    }
    if (pendingQubits.length === 0) {
      return lang === 'es'
        ? `Modo ${effectiveTool.toUpperCase()}: selecciona en el "+" el qubit ${effectiveTool === 'swap' ? 'A' : 'de control (c1)'}.`
        : `${effectiveTool.toUpperCase()} mode: click "+" to pick ${effectiveTool === 'swap' ? 'first qubit' : 'control qubit (c1)'}.`;
    }
    if (neededArity === 3 && pendingQubits.length === 1) {
      return lang === 'es'
        ? `CCX: control c1 = q${pendingQubits[0]}. Ahora elige el segundo control (c2).`
        : `CCX: control c1 = q${pendingQubits[0]}. Now pick second control (c2).`;
    }
    return lang === 'es'
      ? `${effectiveTool.toUpperCase()}: origen = [${pendingQubits.map((q) => `q${q}`).join(', ')}]. Ahora elige el qubit objetivo (target).`
      : `${effectiveTool.toUpperCase()}: source = [${pendingQubits.map((q) => `q${q}`).join(', ')}]. Now click target wire.`;
  }, [effectiveTool, lang, neededArity, pendingQubits]);

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
      {/* Gate Tool Palette */}
      <div>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.5rem' }}>
          <span style={{ fontSize: '0.82rem', fontWeight: 700, color: 'var(--text-muted)' }}>
            {lang === 'es' ? 'Herramienta activa del lienzo SVG:' : 'Active SVG canvas gate tool:'}
          </span>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', flexWrap: 'wrap' }}>
            {needsParam && (
              <label style={{ fontSize: '0.82rem', display: 'inline-flex', alignItems: 'center', gap: '0.35rem' }}>
                θ (rad):
                <input
                  type="number"
                  step="0.15"
                  className="input-field"
                  style={{ width: '82px', minWidth: '82px', padding: '0.25rem 0.45rem' }}
                  value={angleRad}
                  onChange={(e) => setAngleRad(Number(e.target.value) || 0)}
                />
              </label>
            )}
            <button type="button" className="icon-btn" onClick={onClear}>
              <Trash2 size={13} />
              {lang === 'es' ? 'Limpiar' : 'Clear'} ({gates.length})
            </button>
          </div>
        </div>

        <div className="gate-palette" role="group" aria-label={lang === 'es' ? 'Compuertas de 1 qubit' : 'Single-qubit gates'}>
          {(['h', 'x', 'y', 'z', 's', 't', 'rx', 'ry', 'rz', 'p'] as ToolId[]).map((tool) => (
            <button
              key={tool}
              type="button"
              className="gate-btn"
              aria-pressed={effectiveTool === tool}
              onClick={() => handleSelectTool(tool)}
            >
              {tool.toUpperCase()}
              {PARAM_GATES.has(tool) ? '(θ)' : ''}
            </button>
          ))}
          {numQubits >= 2 &&
            (['cx', 'cz', 'swap', 'cp'] as ToolId[]).map((tool) => (
              <button
                key={tool}
                type="button"
                className="gate-btn"
                aria-pressed={effectiveTool === tool}
                onClick={() => handleSelectTool(tool)}
              >
                {tool.toUpperCase()}
                {tool === 'cp' ? '(θ)' : ''}
              </button>
            ))}
          {numQubits >= 3 && (
            <button
              type="button"
              className="gate-btn"
              aria-pressed={effectiveTool === 'ccx'}
              onClick={() => handleSelectTool('ccx')}
            >
              CCX
            </button>
          )}
        </div>
      </div>

      {/* Guidance + Cancel pending */}
      <div
        style={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          gap: '0.5rem',
          flexWrap: 'wrap',
          fontSize: '0.8rem',
          color: pendingQubits.length > 0 ? 'var(--accent)' : 'var(--text-muted)',
          fontWeight: pendingQubits.length > 0 ? 600 : 400,
        }}
      >
        <span>{promptMessage}</span>
        {pendingQubits.length > 0 && (
          <button type="button" className="icon-btn" onClick={() => setPendingQubits([])}>
            <X size={13} />
            {lang === 'es' ? 'Cancelar selección' : 'Cancel'}
          </button>
        )}
      </div>

      {/* Interactive SVG Circuit Wire Diagram */}
      <div className="circuit-canvas-wrap">
        <svg
          width={width}
          height={height}
          viewBox={`0 0 ${width} ${height}`}
          role="img"
          aria-label={lang === 'es' ? 'Diagrama interactivo de circuito cuántico' : 'Interactive quantum circuit wire diagram'}
        >
          {/* Horizontal Qubit Wires */}
          {Array.from({ length: numQubits }, (_, q) => {
            const y = wireY(q);
            return (
              <g key={`wire-${q}`}>
                <text
                  x={12}
                  y={y}
                  dominantBaseline="middle"
                  fill="var(--text)"
                  fontSize="12"
                  fontWeight="700"
                  fontFamily="var(--font-mono)"
                >
                  |0⟩ q{q}
                </text>
                <line
                  x1={LEFT_PAD - 4}
                  y1={y}
                  x2={width - RIGHT_PAD + 4}
                  y2={y}
                  stroke="var(--border-strong)"
                  strokeWidth="2"
                />
              </g>
            );
          })}

          {/* Placed Gates */}
          {placedGates.map(({ gate, idx, col }) => {
            const name = gate.name.toLowerCase();
            const cx = colCenterX(col);
            const isStepActive = activeGateIndex !== null && idx === activeGateIndex;
            const isPastStep = activeGateIndex !== null && idx < activeGateIndex;
            const t = gate.targets.filter((q) => q >= 0 && q < numQubits);
            if (t.length === 0 && name !== 'barrier') return null;
            const color = gateFillToken(name);
            const paramStr =
              gate.params && gate.params.length > 0
                ? `${gate.params[0].toFixed(2)}`
                : '';
            const tooltip = `${name.toUpperCase()}(${t.map((q) => `q${q}`).join(', ')})${
              paramStr ? ` θ=${paramStr}` : ''
            } · ${lang === 'es' ? 'Clic para eliminar' : 'Click to remove'}`;

            const handleKey = (e: React.KeyboardEvent) => {
              if (e.key === 'Enter' || e.key === ' ') {
                e.preventDefault();
                onRemoveGate(idx);
              }
            };

            if (name === 'barrier') {
              return (
                <g
                  key={`g-${idx}`}
                  className="circuit-gate-node"
                  role="button"
                  tabIndex={0}
                  aria-label={tooltip}
                  onClick={() => onRemoveGate(idx)}
                  onKeyDown={handleKey}
                >
                  <title>{tooltip}</title>
                  <line
                    x1={cx}
                    y1={wireY(0) - 18}
                    x2={cx}
                    y2={wireY(numQubits - 1) + 18}
                    stroke="var(--text-muted)"
                    strokeWidth="2"
                    strokeDasharray="5 4"
                  />
                  <rect x={cx - 8} y={wireY(0) - 12} width={16} height={14} rx={4} fill="var(--surface-alt)" stroke="var(--border-strong)" />
                  <text x={cx} y={wireY(0) - 5} textAnchor="middle" dominantBaseline="middle" fontSize="9" fill="var(--text-muted)" fontFamily="var(--font-mono)">
                    ||
                  </text>
                </g>
              );
            }

            if (t.length === 1) {
              const y = wireY(t[0]);
              return (
                <g
                  key={`g-${idx}`}
                  className="circuit-gate-node"
                  role="button"
                  tabIndex={0}
                  aria-label={tooltip}
                  onClick={() => onRemoveGate(idx)}
                  onKeyDown={handleKey}
                  opacity={activeGateIndex !== null && !isStepActive && !isPastStep ? 0.48 : 1}
                >
                  <title>{tooltip}</title>
                  {isStepActive && (
                    <rect
                      x={cx - 24}
                      y={y - 22}
                      width={48}
                      height={44}
                      rx={10}
                      fill="none"
                      stroke="var(--accent)"
                      strokeWidth="2.5"
                      strokeDasharray="4 2"
                    />
                  )}
                  <rect
                    x={cx - 19}
                    y={y - 17}
                    width={38}
                    height={34}
                    rx={7}
                    fill="var(--surface)"
                    stroke={color}
                    strokeWidth="2"
                  />
                  <text
                    x={cx}
                    y={paramStr ? y - 3 : y + 1}
                    textAnchor="middle"
                    dominantBaseline="middle"
                    fill={color}
                    fontSize="12"
                    fontWeight="700"
                    fontFamily="var(--font-mono)"
                  >
                    {gateLabel(name)}
                  </text>
                  {paramStr && (
                    <text
                      x={cx}
                      y={y + 10}
                      textAnchor="middle"
                      dominantBaseline="middle"
                      fill="var(--text-muted)"
                      fontSize="8.5"
                      fontFamily="var(--font-mono)"
                    >
                      {paramStr}
                    </text>
                  )}
                </g>
              );
            }

            // Multi-qubit gate (2Q or 3Q)
            const ys = t.map((q) => wireY(q));
            const topY = Math.min(...ys);
            const botY = Math.max(...ys);

            return (
              <g
                key={`g-${idx}`}
                className="circuit-gate-node"
                role="button"
                tabIndex={0}
                aria-label={tooltip}
                onClick={() => onRemoveGate(idx)}
                onKeyDown={handleKey}
                opacity={activeGateIndex !== null && !isStepActive && !isPastStep ? 0.48 : 1}
              >
                <title>{tooltip}</title>
                {isStepActive && (
                  <rect
                    x={cx - 23}
                    y={topY - 20}
                    width={46}
                    height={botY - topY + 40}
                    rx={10}
                    fill="none"
                    stroke="var(--accent)"
                    strokeWidth="2.5"
                    strokeDasharray="4 2"
                  />
                )}
                <line x1={cx} y1={topY} x2={cx} y2={botY} stroke={color} strokeWidth="2.4" />

                {name === 'swap' ? (
                  t.map((q) => {
                    const y = wireY(q);
                    return (
                      <g key={q}>
                        <circle cx={cx} cy={y} r={11} fill="var(--surface)" stroke={color} strokeWidth="1.5" />
                        <line x1={cx - 6} y1={y - 6} x2={cx + 6} y2={y + 6} stroke={color} strokeWidth="2.2" />
                        <line x1={cx - 6} y1={y + 6} x2={cx + 6} y2={y - 6} stroke={color} strokeWidth="2.2" />
                      </g>
                    );
                  })
                ) : name === 'cz' ? (
                  t.map((q) => (
                    <circle key={q} cx={cx} cy={wireY(q)} r={6.5} fill={color} stroke="var(--surface)" strokeWidth="1.5" />
                  ))
                ) : (
                  <>
                    {/* Control dots */}
                    {t.slice(0, -1).map((cq) => (
                      <circle
                        key={`c-${cq}`}
                        cx={cx}
                        cy={wireY(cq)}
                        r={6}
                        fill={color}
                        stroke="var(--surface)"
                        strokeWidth="1.5"
                      />
                    ))}
                    {/* Target node */}
                    {(() => {
                      const tq = t[t.length - 1];
                      const ty = wireY(tq);
                      if (name === 'cx' || name === 'ccx') {
                        return (
                          <g>
                            <circle cx={cx} cy={ty} r={13} fill="var(--surface)" stroke={color} strokeWidth="2.2" />
                            <line x1={cx - 8} y1={ty} x2={cx + 8} y2={ty} stroke={color} strokeWidth="2" />
                            <line x1={cx} y1={ty - 8} x2={cx} y2={ty + 8} stroke={color} strokeWidth="2" />
                          </g>
                        );
                      }
                      return (
                        <g>
                          <rect
                            x={cx - 19}
                            y={ty - 16}
                            width={38}
                            height={32}
                            rx={6}
                            fill="var(--surface)"
                            stroke={color}
                            strokeWidth="2"
                          />
                          <text
                            x={cx}
                            y={paramStr ? ty - 3 : ty + 1}
                            textAnchor="middle"
                            dominantBaseline="middle"
                            fill={color}
                            fontSize="11"
                            fontWeight="700"
                            fontFamily="var(--font-mono)"
                          >
                            {name.replace(/^c/, '').toUpperCase()}
                          </text>
                          {paramStr && (
                            <text
                              x={cx}
                              y={ty + 9}
                              textAnchor="middle"
                              dominantBaseline="middle"
                              fill="var(--text-muted)"
                              fontSize="8"
                              fontFamily="var(--font-mono)"
                            >
                              {paramStr}
                            </text>
                          )}
                        </g>
                      );
                    })()}
                  </>
                )}
              </g>
            );
          })}

          {/* Append "+" Slots on Rightmost Column */}
          {Array.from({ length: numQubits }, (_, q) => {
            const slotX = colCenterX(gateCols);
            const y = wireY(q);
            const pendingIdx = pendingQubits.indexOf(q);
            const isPending = pendingIdx !== -1;
            const slotText = isPending
              ? neededArity === 3 && pendingIdx === 1
                ? 'c2'
                : 'c1'
              : '+';

            return (
              <g
                key={`add-${q}`}
                style={{ cursor: 'pointer' }}
                role="button"
                tabIndex={0}
                aria-label={`Add ${effectiveTool.toUpperCase()} on qubit q${q}`}
                onClick={() => handleWireClick(q)}
                onKeyDown={(e) => {
                  if (e.key === 'Enter' || e.key === ' ') {
                    e.preventDefault();
                    handleWireClick(q);
                  }
                }}
              >
                <title>
                  {lang === 'es'
                    ? `Insertar ${effectiveTool.toUpperCase()} en q${q}`
                    : `Insert ${effectiveTool.toUpperCase()} on q${q}`}
                </title>
                <rect
                  x={slotX - 14}
                  y={y - 14}
                  width={28}
                  height={28}
                  rx={7}
                  fill={isPending ? 'var(--accent)' : 'var(--surface)'}
                  stroke={isPending ? 'var(--accent)' : 'var(--border-strong)'}
                  strokeDasharray={isPending ? undefined : '3 2'}
                  strokeWidth="1.5"
                />
                <text
                  x={slotX}
                  y={y + 1}
                  textAnchor="middle"
                  dominantBaseline="middle"
                  fill={isPending ? 'var(--on-accent, #ffffff)' : 'var(--text-muted)'}
                  fontSize={isPending ? '10' : '14'}
                  fontWeight="700"
                  fontFamily="var(--font-mono)"
                >
                  {slotText}
                </text>
              </g>
            );
          })}
        </svg>
      </div>
    </div>
  );
});
