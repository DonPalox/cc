import React from 'react';
import { useLanguage } from '../../i18n/LanguageContext';
import type { TrackSummary } from '../../types';

interface PrerequisiteGraphProps {
  tracks: TrackSummary[];
  trackProgressMap: Map<string, { completed: number; total: number; percent: number }>;
  trackAlertCounts?: Record<string, number>;
  onSelectTrack: (track: TrackSummary) => void;
}

interface NodePos {
  x: number;
  y: number;
}

const NODE_W = 192;
const NODE_H = 52;

const LAYOUT: Record<string, NodePos> = {
  'core-pre0': { x: 20, y: 20 },
  'core-math': { x: 20, y: 92 },
  'core-qm': { x: 20, y: 164 },
  'core-programming': { x: 20, y: 236 },
  'spec-algorithms': { x: 266, y: 20 },
  'spec-hardware': { x: 266, y: 92 },
  'spec-qec': { x: 266, y: 164 },
  'spec-software': { x: 266, y: 236 },
  'spec-chemistry': { x: 512, y: 54 },
  'spec-crypto': { x: 512, y: 132 },
  'spec-qml': { x: 512, y: 210 },
  'spec-qcvv': { x: 758, y: 54 },
  'spec-qit-tn': { x: 758, y: 132 },
  'spec-ftqc-eng': { x: 758, y: 210 },
};

export const PrerequisiteGraph: React.FC<PrerequisiteGraphProps> = ({
  tracks,
  trackProgressMap,
  trackAlertCounts = {},
  onSelectTrack,
}) => {
  const { lang, pick } = useLanguage();

  const sortedTracks = [...tracks].sort((a, b) => a.phase_order - b.phase_order);
  const positions = new Map<string, NodePos>();
  let extraIdx = 0;
  for (const tr of sortedTracks) {
    const preset = LAYOUT[tr.id];
    if (preset) {
      positions.set(tr.id, preset);
    } else {
      const col = extraIdx % 4;
      const row = Math.floor(extraIdx / 4);
      positions.set(tr.id, {
        x: 20 + col * 246,
        y: 316 + row * 72,
      });
      extraIdx += 1;
    }
  }

  const maxBottom = Math.max(
    305,
    ...Array.from(positions.values()).map((pos) => pos.y + NODE_H + 20),
  );

  const edges: { from: NodePos; to: NodePos; key: string }[] = [];
  for (const tr of sortedTracks) {
    const toPos = positions.get(tr.id);
    if (!toPos) continue;
    for (const preId of tr.prerequisites) {
      const fromPos = positions.get(preId);
      if (!fromPos) continue;
      edges.push({ from: fromPos, to: toPos, key: `${preId}->${tr.id}` });
    }
  }

  return (
    <div className="qec-svg-wrap" style={{ padding: '0.85rem' }}>
      <svg
        width="100%"
        viewBox={`0 0 976 ${maxBottom}`}
        style={{ maxWidth: '976px', height: 'auto', display: 'block' }}
        role="img"
        aria-label={lang === 'es' ? 'Grafo de dependencias curriculares' : 'Curriculum dependency graph'}
      >
        <defs>
          <marker
            id="prereq-arrow"
            markerWidth="8"
            markerHeight="8"
            refX="7"
            refY="4"
            orient="auto"
          >
            <path d="M 0 1 L 7 4 L 0 7 z" fill="var(--accent)" fillOpacity="0.7" />
          </marker>
        </defs>

        {/* Directed dependency edges */}
        {edges.map(({ from, to, key }) => {
          const sameCol = Math.abs(from.x - to.x) < 20;
          if (sameCol) {
            const x = from.x + NODE_W / 2;
            return (
              <line
                key={key}
                x1={x}
                y1={from.y + NODE_H}
                x2={x}
                y2={to.y - 3}
                stroke="var(--accent)"
                strokeOpacity="0.65"
                strokeWidth="2"
                markerEnd="url(#prereq-arrow)"
              />
            );
          }
          const x1 = from.x + NODE_W;
          const y1 = from.y + NODE_H / 2;
          const x2 = to.x - 4;
          const y2 = to.y + NODE_H / 2;
          const midX = (x1 + x2) / 2;
          return (
            <path
              key={key}
              d={`M ${x1} ${y1} C ${midX} ${y1}, ${midX} ${y2}, ${x2} ${y2}`}
              fill="none"
              stroke="var(--accent)"
              strokeOpacity="0.45"
              strokeWidth="1.8"
              markerEnd="url(#prereq-arrow)"
            />
          );
        })}

        {/* Track nodes */}
        {sortedTracks.map((track) => {
          const pos = positions.get(track.id);
          if (!pos) return null;
          const stats = trackProgressMap.get(track.id) || {
            completed: 0,
            total: track.lessons.length,
            percent: 0,
          };
          const alerts = trackAlertCounts[track.id] || 0;
          const isComplete = stats.total > 0 && stats.completed === stats.total;
          const shortTitle = pick(track.title).replace(/^(Pre-Fase|Pre-Phase|Fase|Phase|\d+)\s*\d*\s*·\s*/, '');

          return (
            <g
              key={track.id}
              style={{ cursor: 'pointer' }}
              role="button"
              tabIndex={0}
              aria-label={`${pick(track.title)} (${stats.percent}%)`}
              onClick={() => onSelectTrack(track)}
              onKeyDown={(e) => {
                if (e.key === 'Enter' || e.key === ' ') {
                  e.preventDefault();
                  onSelectTrack(track);
                }
              }}
            >
              <title>
                {pick(track.title)}: {stats.completed}/{stats.total} ({stats.percent}%)
              </title>
              <rect
                x={pos.x}
                y={pos.y}
                width={NODE_W}
                height={NODE_H}
                rx="10"
                fill="var(--surface)"
                stroke={isComplete ? 'var(--emerald)' : 'var(--border-strong)'}
                strokeWidth={isComplete ? '2' : '1.4'}
              />
              {/* Progress bar strip at bottom of node */}
              <rect
                x={pos.x + 8}
                y={pos.y + NODE_H - 9}
                width={(NODE_W - 16) * (stats.percent / 100)}
                height="4"
                rx="2"
                fill={isComplete ? 'var(--emerald)' : 'var(--accent)'}
              />
              <text
                x={pos.x + 10}
                y={pos.y + 18}
                fontSize="10"
                fontWeight="700"
                fontFamily="var(--font-mono)"
                fill="var(--accent)"
              >
                {track.badge} · {stats.percent}%
              </text>
              <text
                x={pos.x + 10}
                y={pos.y + 34}
                fontSize="11"
                fontWeight="600"
                fill="var(--text)"
              >
                {shortTitle.length > 25 ? `${shortTitle.slice(0, 23)}…` : shortTitle}
              </text>
              {alerts > 0 && (
                <g>
                  <circle cx={pos.x + NODE_W - 14} cy={pos.y + 14} r="9" fill="var(--amber)" />
                  <text
                    x={pos.x + NODE_W - 14}
                    y={pos.y + 15}
                    textAnchor="middle"
                    dominantBaseline="middle"
                    fontSize="9"
                    fontWeight="700"
                    fill="var(--on-accent)"
                    fontFamily="var(--font-mono)"
                  >
                    +{alerts}
                  </text>
                </g>
              )}
            </g>
          );
        })}
      </svg>
    </div>
  );
};
