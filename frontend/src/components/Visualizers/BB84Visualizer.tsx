import React, { useEffect, useState } from 'react';
import { Eye, EyeOff, FastForward, RefreshCw, ShieldAlert, ShieldCheck, StepForward } from 'lucide-react';
import { useLanguage } from '../../i18n/LanguageContext';

interface BB84VisualizerProps {
  initialEveEnabled?: boolean;
  onStateChange?: (payload: { eveEnabled: boolean; qberPct: number; siftedCount: number }) => void;
}

type Basis = 'Z' | 'X';

interface PhotonEvent {
  index: number;
  aliceBit: 0 | 1;
  aliceBasis: Basis;
  eveIntercepted: boolean;
  eveBasis: Basis | null;
  eveBit: 0 | 1 | null;
  bobBasis: Basis;
  bobBit: 0 | 1;
  basisMatch: boolean;
  bitError: boolean;
}

function randomBit(): 0 | 1 {
  return Math.random() < 0.5 ? 0 : 1;
}

function randomBasis(): Basis {
  return Math.random() < 0.5 ? 'Z' : 'X';
}

function stateKet(bit: 0 | 1, basis: Basis): { ket: string; arrow: string } {
  if (basis === 'Z') {
    return bit === 0 ? { ket: '|0⟩', arrow: '↑' } : { ket: '|1⟩', arrow: '→' };
  }
  return bit === 0 ? { ket: '|+⟩', arrow: '↗' } : { ket: '|−⟩', arrow: '↖' };
}

function generateRun(count: number, eveEnabled: boolean, eveRate: number): PhotonEvent[] {
  const events: PhotonEvent[] = [];
  for (let i = 0; i < count; i++) {
    const aliceBit = randomBit();
    const aliceBasis = randomBasis();

    let sentBit: 0 | 1 = aliceBit;
    let sentBasis: Basis = aliceBasis;

    const eveIntercepted = eveEnabled && Math.random() < eveRate;
    let eveBasis: Basis | null = null;
    let eveBit: 0 | 1 | null = null;

    if (eveIntercepted) {
      eveBasis = randomBasis();
      eveBit = eveBasis === sentBasis ? sentBit : randomBit();
      // Born-rule collapse & resend in Eve's measured eigenstate
      sentBit = eveBit;
      sentBasis = eveBasis;
    }

    const bobBasis = randomBasis();
    const bobBit: 0 | 1 = bobBasis === sentBasis ? sentBit : randomBit();
    const basisMatch = aliceBasis === bobBasis;
    const bitError = basisMatch && aliceBit !== bobBit;

    events.push({
      index: i + 1,
      aliceBit,
      aliceBasis,
      eveIntercepted,
      eveBasis,
      eveBit,
      bobBasis,
      bobBit,
      basisMatch,
      bitError,
    });
  }
  return events;
}

export const BB84Visualizer: React.FC<BB84VisualizerProps> = React.memo(({
  initialEveEnabled = false,
  onStateChange,
}) => {
  const { lang } = useLanguage();
  const [photonCount, setPhotonCount] = useState<number>(16);
  const [eveEnabled, setEveEnabled] = useState<boolean>(initialEveEnabled);
  const [eveRate, setEveRate] = useState<number>(1.0);
  const [events, setEvents] = useState<PhotonEvent[]>(() =>
    generateRun(16, initialEveEnabled, 1.0),
  );
  const [revealedCount, setRevealedCount] = useState<number>(16);

  const rebuildRun = (
    nextCount = photonCount,
    nextEve = eveEnabled,
    nextRate = eveRate,
    revealAll = true,
  ) => {
    const nextEvents = generateRun(nextCount, nextEve, nextRate);
    setEvents(nextEvents);
    setRevealedCount(revealAll ? nextCount : 1);
  };

  useEffect(() => {
    setEveEnabled(initialEveEnabled);
    setEvents(generateRun(photonCount, initialEveEnabled, eveRate));
    setRevealedCount(photonCount);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [initialEveEnabled]);

  const revealed = events.slice(0, revealedCount);
  const sifted = revealed.filter((e) => e.basisMatch);
  const errorCount = sifted.filter((e) => e.bitError).length;
  const hasSiftedSample = sifted.length > 0;
  const qberPct = hasSiftedSample ? (errorCount / sifted.length) * 100 : 0;
  const isSecure = hasSiftedSample && qberPct < 11.0;

  const latestPhoton = revealed[revealed.length - 1] || null;
  const aliceKey = sifted.map((e) => e.aliceBit).join('');
  const bobKey = sifted.map((e) => e.bobBit).join('');

  useEffect(() => {
    onStateChange?.({ eveEnabled, qberPct, siftedCount: sifted.length });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [eveEnabled, qberPct, sifted.length]);

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.15rem' }}>
      {/* Controls Card */}
      <div className="card-panel" style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.75rem', alignItems: 'center' }}>
          <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', alignItems: 'center' }}>
            <label style={{ fontSize: '0.86rem' }}>
              {lang === 'es' ? 'Fotones:' : 'Photons:'}{' '}
              <select
                className="input-field"
                style={{ minWidth: '72px', padding: '0.3rem 0.45rem' }}
                value={photonCount}
                onChange={(e) => {
                  const n = Number(e.target.value);
                  setPhotonCount(n);
                  rebuildRun(n, eveEnabled, eveRate, true);
                }}
              >
                {[8, 16, 24].map((n) => (
                  <option key={n} value={n}>
                    {n}
                  </option>
                ))}
              </select>
            </label>

            <button
              type="button"
              className="gate-btn"
              aria-pressed={eveEnabled}
              onClick={() => {
                const next = !eveEnabled;
                setEveEnabled(next);
                rebuildRun(photonCount, next, eveRate, true);
              }}
            >
              {eveEnabled ? <Eye size={14} /> : <EyeOff size={14} />}{' '}
              {eveEnabled ? 'Eve ON' : 'Eve OFF'}
            </button>

            {eveEnabled && (
              <label style={{ fontSize: '0.84rem', display: 'flex', alignItems: 'center', gap: '0.45rem' }}>
                <span>
                  {lang === 'es' ? 'Intercepción Eve:' : 'Eve intercept:'} {(eveRate * 100).toFixed(0)}%
                </span>
                <input
                  type="range"
                  min="0.2"
                  max="1"
                  step="0.2"
                  value={eveRate}
                  onChange={(e) => {
                    const r = Number(e.target.value);
                    setEveRate(r);
                    rebuildRun(photonCount, eveEnabled, r, true);
                  }}
                />
              </label>
            )}
          </div>

          <div style={{ display: 'flex', gap: '0.45rem', flexWrap: 'wrap' }}>
            <button
              type="button"
              className="btn-secondary"
              onClick={() => rebuildRun(photonCount, eveEnabled, eveRate, false)}
            >
              <RefreshCw size={14} />
              {lang === 'es' ? 'Paso a paso (1)' : 'Step-by-step (1)'}
            </button>
            <button
              type="button"
              className="btn-secondary"
              disabled={revealedCount >= events.length}
              onClick={() => setRevealedCount((c) => Math.min(events.length, c + 1))}
            >
              <StepForward size={14} />
              {lang === 'es' ? 'Siguiente fotón' : 'Next photon'}
            </button>
            <button
              type="button"
              className="btn-primary"
              onClick={() => setRevealedCount(events.length)}
            >
              <FastForward size={14} />
              {lang === 'es' ? 'Revelar todos' : 'Reveal all'}
            </button>
          </div>
        </div>

        {/* Active Photon Optical Channel Animation Banner */}
        {latestPhoton && (
          <div
            style={{
              display: 'grid',
              gridTemplateColumns: 'repeat(auto-fit, minmax(170px, 1fr))',
              gap: '0.65rem',
              padding: '0.85rem',
              borderRadius: 'var(--radius-sm)',
              background: 'var(--surface-alt)',
              border: '1px solid var(--border)',
              fontFamily: 'var(--font-mono)',
              fontSize: '0.82rem',
            }}
          >
            <div>
              <strong>Alice (#{latestPhoton.index}):</strong>{' '}
              {stateKet(latestPhoton.aliceBit, latestPhoton.aliceBasis).arrow}{' '}
              {stateKet(latestPhoton.aliceBit, latestPhoton.aliceBasis).ket} ({latestPhoton.aliceBasis}, bit={latestPhoton.aliceBit})
            </div>
            <div style={{ color: latestPhoton.eveIntercepted ? 'var(--rose)' : 'var(--text-muted)' }}>
              <strong>Canal / Eve:</strong>{' '}
              {latestPhoton.eveIntercepted && latestPhoton.eveBasis
                ? lang === 'es'
                  ? `Midió en ${latestPhoton.eveBasis} → reenvió ${stateKet(latestPhoton.eveBit!, latestPhoton.eveBasis).ket}`
                  : `Probed in ${latestPhoton.eveBasis} → resent ${stateKet(latestPhoton.eveBit!, latestPhoton.eveBasis).ket}`
                : lang === 'es'
                  ? 'Sin espía (canal intacto)'
                  : 'No eavesdropper'}
            </div>
            <div>
              <strong>Bob:</strong>{' '}
              {latestPhoton.bobBasis} ({latestPhoton.basisMatch ? 'Match ✓' : 'Mismatch ·'}) → bit={latestPhoton.bobBit}
            </div>
          </div>
        )}
      </div>

      {/* Live QBER Gauge & Sifted Keys */}
      <div className="card-panel" style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.5rem' }}>
          <strong
            style={{
              display: 'flex',
              alignItems: 'center',
              gap: '0.45rem',
              color: !hasSiftedSample ? 'var(--amber)' : isSecure ? 'var(--emerald)' : 'var(--rose)',
            }}
          >
            {isSecure ? <ShieldCheck size={18} /> : <ShieldAlert size={18} />}
            QBER = {qberPct.toFixed(1)}% ({errorCount}/{sifted.length}):{' '}
            {!hasSiftedSample
              ? lang === 'es'
                ? 'Muestra insuficiente (0 bits tamizados, revela más fotones)'
                : 'Insufficient sample (0 sifted bits, reveal more photons)'
              : isSecure
                ? lang === 'es'
                  ? 'Canal Seguro (por debajo del límite 11%)'
                  : 'Channel Secure (below 11% threshold)'
                : lang === 'es'
                  ? '¡Espía Detectado! Abortar clave'
                  : 'Eavesdropper Detected! Abort key'}
          </strong>
          <span className="mini-tag">
            {lang === 'es' ? 'Bits tamizados:' : 'Sifted bits:'} {sifted.length}/{revealed.length}
          </span>
        </div>

        <div className="qber-meter" aria-label={`QBER ${qberPct.toFixed(1)}%`}>
          <div
            className="qber-fill"
            style={{
              width: `${Math.min(100, qberPct * 2)}%`,
              background: isSecure ? 'var(--emerald)' : 'var(--rose)',
            }}
          />
          <div
            className="qber-threshold"
            title="Shor-Preskill 11% security bound"
          />
        </div>
        <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>
          {lang === 'es'
            ? 'Barra negra vertical = umbral de seguridad Shor–Preskill (11%). Eve interceptando al 100% produce ~25% QBER en promedio.'
            : 'Vertical dark tick = Shor–Preskill 11% security limit. Full intercept-and-resend induces ~25% expected QBER.'}
        </div>

        <div style={{ fontFamily: 'var(--font-mono)', fontSize: '0.82rem', display: 'grid', gap: '0.25rem' }}>
          <div>
            <strong>Alice key:</strong> {aliceKey || '(vacía / empty)'}
          </div>
          <div>
            <strong>Bob key:&nbsp;&nbsp;</strong> {bobKey || '(vacía / empty)'}
          </div>
        </div>
      </div>

      {/* Photon Strip */}
      <div className="bb84-strip">
        {revealed.map((ev) => {
          const { arrow, ket } = stateKet(ev.aliceBit, ev.aliceBasis);
          const cardClass = ev.bitError
            ? 'bb84-card is-error'
            : ev.basisMatch
              ? 'bb84-card is-match'
              : 'bb84-card';
          return (
            <div key={ev.index} className={cardClass}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <strong>#{ev.index}</strong>
                <span>{arrow} {ket}</span>
              </div>
              <div>A: {ev.aliceBasis} · {ev.aliceBit}</div>
              <div style={{ color: ev.eveIntercepted ? 'var(--rose)' : 'var(--text-muted)' }}>
                E: {ev.eveIntercepted ? `${ev.eveBasis}→${ev.eveBit}` : '-'}
              </div>
              <div>B: {ev.bobBasis} · {ev.bobBit}</div>
              <div style={{ fontWeight: 700, color: ev.bitError ? 'var(--rose)' : ev.basisMatch ? 'var(--emerald)' : 'var(--text-muted)' }}>
                {ev.bitError ? 'ERROR!' : ev.basisMatch ? 'KEEP ✓' : 'DISCARD'}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
});
