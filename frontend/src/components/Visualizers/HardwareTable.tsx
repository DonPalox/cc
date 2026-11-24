import React, { useEffect, useState } from 'react';
import { api } from '../../api/client';
import { useLanguage } from '../../i18n/LanguageContext';
import type { HardwarePlatform } from '../../types';

interface HardwareTableProps {
  initialFilter?: string | null;
  onStateChange?: (state: { selectedId: string; visitedIds: string[] }) => void;
}

export const HardwareTable: React.FC<HardwareTableProps> = ({ initialFilter, onStateChange }) => {
  const { lang, pick, t } = useLanguage();
  const [platforms, setPlatforms] = useState<HardwarePlatform[]>([]);
  const initId = initialFilter && initialFilter !== 'all' ? initialFilter : 'all';
  const [selectedId, setSelectedId] = useState<string>(initId);
  const [visitedIds, setVisitedIds] = useState<string[]>([initId]);

  useEffect(() => {
    api.getHardware().then((res) => setPlatforms(res.platforms));
  }, []);

  const handleSelectFilter = (nextId: string) => {
    setSelectedId(nextId);
    const nextVisited = visitedIds.includes(nextId) ? visitedIds : [...visitedIds, nextId];
    setVisitedIds(nextVisited);
    onStateChange?.({ selectedId: nextId, visitedIds: nextVisited });
  };

  const visible =
    selectedId === 'all' ? platforms : platforms.filter((p) => p.id === selectedId);

  const colHeaders =
    lang === 'es'
      ? [
          'Plataforma Física',
          'Qubit Físico',
          'Coherencia (T1 / T2)',
          'Fidelidad 1Q',
          'Fidelidad 2Q',
          'Velocidad Puerta',
          'Conectividad',
          'Temperatura',
          'Líderes / Sistemas',
          'Fortalezas y Cuellos de Botella',
        ]
      : [
          'Physical Platform',
          'Physical Qubit',
          'Coherence (T1 / T2)',
          '1Q Fidelity',
          '2Q Fidelity',
          'Gate Speed',
          'Connectivity',
          'Temperature',
          'Leading Systems',
          'Strengths & Bottlenecks',
        ];

  const cssLabelVars = {
    '--label-2': `"${colHeaders[1]}"`,
    '--label-3': `"${colHeaders[2]}"`,
    '--label-4': `"${colHeaders[3]}"`,
    '--label-5': `"${colHeaders[4]}"`,
    '--label-6': `"${colHeaders[5]}"`,
    '--label-7': `"${colHeaders[6]}"`,
    '--label-8': `"${colHeaders[7]}"`,
    '--label-9': `"${colHeaders[8]}"`,
    '--label-10': `"${colHeaders[9]}"`,
  } as React.CSSProperties;

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
      <div>
        <h2 style={{ marginBottom: '0.35rem' }}>{t('hardwareTitle')}</h2>
        <p style={{ color: 'var(--text-muted)', margin: 0 }}>{t('hardwareSubtitle')}</p>
      </div>

      <div style={{ display: 'flex', gap: '0.45rem', flexWrap: 'wrap' }}>
        <button
          type="button"
          className={selectedId === 'all' ? 'btn-primary' : 'btn-secondary'}
          onClick={() => handleSelectFilter('all')}
        >
          {t('allFilter')} ({platforms.length})
        </button>
        {platforms.map((p) => (
          <button
            key={p.id}
            type="button"
            className={selectedId === p.id ? 'btn-primary' : 'btn-secondary'}
            onClick={() => handleSelectFilter(p.id)}
          >
            {pick(p.name).split('(')[0].trim()}
          </button>
        ))}
      </div>

      <div
        tabIndex={0}
        role="region"
        aria-labelledby="hw-table-caption"
        className="table-wrapper"
      >
        <table className="hw-table" style={cssLabelVars}>
          <caption id="hw-table-caption">
            {lang === 'es'
              ? 'Benchmark de Arquitecturas Cuánticas (2025–2026)'
              : 'Quantum Hardware Architectures Benchmark (2025–2026)'}
          </caption>
          <thead>
            <tr>
              {colHeaders.map((h) => (
                <th key={h} scope="col">
                  {h}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {visible.map((p) => (
              <tr key={p.id}>
                <th scope="row">{pick(p.name)}</th>
                <td>{pick(p.physical_qubit)}</td>
                <td>{pick(p.t1_t2)}</td>
                <td>
                  <code>{p.fidelity_1q}</code>
                </td>
                <td>
                  <code>{p.fidelity_2q}</code>
                </td>
                <td>{pick(p.gate_speed)}</td>
                <td>{pick(p.connectivity)}</td>
                <td>{p.temperature}</td>
                <td>{p.leaders}</td>
                <td>
                  <div style={{ marginBottom: '0.35rem' }}>
                    <strong style={{ color: 'var(--emerald)' }}>+</strong> {pick(p.strengths)}
                  </div>
                  <div>
                    <strong style={{ color: 'var(--rose)' }}>−</strong> {pick(p.bottlenecks)}
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};
