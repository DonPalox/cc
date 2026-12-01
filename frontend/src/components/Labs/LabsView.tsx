import React, { Suspense, useEffect, useState } from 'react';
import { useLanguage } from '../../i18n/LanguageContext';
import type { SavedCircuitRecord } from '../../types';

const BB84Visualizer = React.lazy(() =>
  import('../Visualizers/BB84Visualizer').then((m) => ({ default: m.BB84Visualizer })),
);
const BlochSphere3D = React.lazy(() =>
  import('../Visualizers/BlochSphere3D').then((m) => ({ default: m.BlochSphere3D })),
);
const CircuitStudio = React.lazy(() =>
  import('../Visualizers/CircuitStudio').then((m) => ({ default: m.CircuitStudio })),
);
const CodeSandbox = React.lazy(() =>
  import('../Visualizers/CodeSandbox').then((m) => ({ default: m.CodeSandbox })),
);
const LinearAlgebraLab = React.lazy(() =>
  import('../Visualizers/LinearAlgebraLab').then((m) => ({ default: m.LinearAlgebraLab })),
);
const SurfaceCodeLab = React.lazy(() =>
  import('../Visualizers/SurfaceCodeLab').then((m) => ({ default: m.SurfaceCodeLab })),
);
const VariationalLandscapeLab = React.lazy(() =>
  import('../Visualizers/VariationalLandscapeLab').then((m) => ({
    default: m.VariationalLandscapeLab,
  })),
);
const QmigrateLab = React.lazy(() =>
  import('../Visualizers/QmigrateLab').then((m) => ({ default: m.QmigrateLab })),
);

export type LabTabId =
  | 'linear'
  | 'bloch'
  | 'circuit'
  | 'surface_code'
  | 'bb84'
  | 'variational'
  | 'sandbox'
  | 'qmigrate';

interface LabsViewProps {
  initialLab?: LabTabId;
  onLabChange?: (lab: LabTabId) => void;
  sandboxInitialCode?: string | null;
  sandboxCodeSource?: string | null;
  savedCircuits: SavedCircuitRecord[];
  onSavedCircuitsChanged: () => void;
}

export const LabsView: React.FC<LabsViewProps> = ({
  initialLab = 'circuit',
  onLabChange,
  sandboxInitialCode = null,
  sandboxCodeSource = null,
  savedCircuits,
  onSavedCircuitsChanged,
}) => {
  const { t } = useLanguage();
  const [activeLab, setActiveLab] = useState<LabTabId>(initialLab);
  const [visitedLabs, setVisitedLabs] = useState<Set<LabTabId>>(() => new Set([initialLab]));

  useEffect(() => {
    setActiveLab(initialLab);
    setVisitedLabs((prev) => {
      if (prev.has(initialLab)) return prev;
      const next = new Set(prev);
      next.add(initialLab);
      return next;
    });
  }, [initialLab]);

  const selectLab = (lab: LabTabId) => {
    setActiveLab(lab);
    setVisitedLabs((prev) => {
      if (prev.has(lab)) return prev;
      const next = new Set(prev);
      next.add(lab);
      return next;
    });
    onLabChange?.(lab);
  };

  const labTabs = [
    { id: 'linear', label: t('labLinearAlg') },
    { id: 'bloch', label: t('labBloch') },
    { id: 'circuit', label: t('labCircuits') },
    { id: 'surface_code', label: t('labSurfaceCode') },
    { id: 'bb84', label: t('labBb84') },
    { id: 'variational', label: t('labVariational') },
    { id: 'sandbox', label: t('labSandbox') },
    { id: 'qmigrate', label: t('labQmigrate') },
  ] as const;

  const handleKeyDown = (e: React.KeyboardEvent, idx: number) => {
    let next: number;
    if (e.key === 'ArrowRight') next = (idx + 1) % labTabs.length;
    else if (e.key === 'ArrowLeft') next = (idx - 1 + labTabs.length) % labTabs.length;
    else if (e.key === 'Home') next = 0;
    else if (e.key === 'End') next = labTabs.length - 1;
    else return;
    e.preventDefault();
    const target = labTabs[next].id;
    selectLab(target);
    document.getElementById(`lab-hub-tab-${target}`)?.focus();
  };

  return (
    <div>
      <h2 style={{ marginBottom: '0.75rem' }}>{t('labsTitle')}</h2>

      <div role="tablist" aria-label={t('labsTitle')}>
        {labTabs.map((tab, idx) => (
          <button
            key={tab.id}
            id={`lab-hub-tab-${tab.id}`}
            type="button"
            role="tab"
            aria-selected={activeLab === tab.id}
            onClick={() => selectLab(tab.id)}
            onKeyDown={(e) => handleKeyDown(e, idx)}
          >
            {tab.label}
          </button>
        ))}
      </div>

      <Suspense
        fallback={
          <div className="card-panel" style={{ marginTop: '0.75rem' }}>
            <p style={{ color: 'var(--text-muted)', margin: 0 }}>Loading lab...</p>
          </div>
        }
      >
        <div role="tabpanel" aria-labelledby="lab-hub-tab-linear" hidden={activeLab !== 'linear'}>
          {visitedLabs.has('linear') && (
            <div className="tab-panel-body">
              <LinearAlgebraLab />
            </div>
          )}
        </div>

        <div role="tabpanel" aria-labelledby="lab-hub-tab-bloch" hidden={activeLab !== 'bloch'}>
          {visitedLabs.has('bloch') && (
            <div className="tab-panel-body">
              <BlochSphere3D />
            </div>
          )}
        </div>

        <div role="tabpanel" aria-labelledby="lab-hub-tab-circuit" hidden={activeLab !== 'circuit'}>
          {visitedLabs.has('circuit') && (
            <div className="tab-panel-body">
              <CircuitStudio
                initialPresetId="bell"
                savedCircuits={savedCircuits}
                onSavedCircuitsChanged={onSavedCircuitsChanged}
              />
            </div>
          )}
        </div>

        <div role="tabpanel" aria-labelledby="lab-hub-tab-surface_code" hidden={activeLab !== 'surface_code'}>
          {visitedLabs.has('surface_code') && (
            <div className="tab-panel-body">
              <SurfaceCodeLab initialDistance={3} />
            </div>
          )}
        </div>

        <div role="tabpanel" aria-labelledby="lab-hub-tab-bb84" hidden={activeLab !== 'bb84'}>
          {visitedLabs.has('bb84') && (
            <div className="tab-panel-body">
              <BB84Visualizer initialEveEnabled={true} />
            </div>
          )}
        </div>

        <div role="tabpanel" aria-labelledby="lab-hub-tab-variational" hidden={activeLab !== 'variational'}>
          {visitedLabs.has('variational') && (
            <div className="tab-panel-body">
              <VariationalLandscapeLab initialMode="vqe_h2" />
            </div>
          )}
        </div>

        <div role="tabpanel" aria-labelledby="lab-hub-tab-sandbox" hidden={activeLab !== 'sandbox'}>
          {visitedLabs.has('sandbox') && (
            <div className="tab-panel-body">
              <CodeSandbox
                initialCode={sandboxInitialCode}
                initialCodeSource={sandboxCodeSource}
              />
            </div>
          )}
        </div>

        <div role="tabpanel" aria-labelledby="lab-hub-tab-qmigrate" hidden={activeLab !== 'qmigrate'}>
          {visitedLabs.has('qmigrate') && (
            <div className="tab-panel-body">
              <QmigrateLab />
            </div>
          )}
        </div>
      </Suspense>
    </div>
  );
};
