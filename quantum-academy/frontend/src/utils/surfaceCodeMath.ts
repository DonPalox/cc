/**
 * Pure geometry, MWPM decoder, and Monte Carlo threshold benchmark helpers
 * for the 2D Rotated Surface Code (usable both in main UI and Web Worker).
 */

export interface StabilizerDef {
  id: string;
  index: number;
  kind: 'Z' | 'X';
  qubits: number[]; // indices r*d + c
  vr: number; // visual row coordinate
  vc: number; // visual col coordinate
  shape: 'square' | 'top' | 'bottom' | 'left' | 'right';
  anchorR: number;
  anchorC: number;
}

export interface RecoveryEdge {
  qubits: number[];
  points: [number, number][]; // visual [row, col] polyline
}

export interface SurfaceGeometry {
  d: number;
  n: number;
  zStabs: StabilizerDef[];
  xStabs: StabilizerDef[];
  zLogical: number[]; // row 0: anticommutes with X_L -> detects logical X error
  xLogical: number[]; // col 0: anticommutes with Z_L -> detects logical Z error
  decodeZDefects: (defects: number[]) => { corr: number[]; chains: RecoveryEdge[] };
  decodeXDefects: (defects: number[]) => { corr: number[]; chains: RecoveryEdge[] };
}

export interface SurfaceBenchmarkResult {
  p: number;
  rateD3: number;
  rateD5: number;
  lambda: number | null;
}

export function buildSyndromeDecoder(
  d: number,
  stabs: StabilizerDef[],
  kind: 'Z' | 'X',
) {
  const n = d * d;
  const m = stabs.length;
  const B = m;
  const adj: { to: number; qubit: number }[][] = Array.from({ length: m + 1 }, () => []);
  const qToS: number[][] = Array.from({ length: n }, () => []);

  stabs.forEach((s, idx) => {
    for (const q of s.qubits) {
      qToS[q].push(idx);
    }
  });

  for (let q = 0; q < n; q++) {
    const list = qToS[q];
    if (list.length === 2) {
      const [u, v] = list;
      adj[u].push({ to: v, qubit: q });
      adj[v].push({ to: u, qubit: q });
    } else if (list.length === 1) {
      const u = list[0];
      adj[u].push({ to: B, qubit: q });
      adj[B].push({ to: u, qubit: q });
    }
  }

  // Shortest paths between all stabilizer nodes and boundary B
  const spDist: number[][] = Array.from({ length: m + 1 }, () => Array(m + 1).fill(999));
  const spQubits: number[][][] = Array.from({ length: m + 1 }, () =>
    Array.from({ length: m + 1 }, () => []),
  );

  for (let src = 0; src <= m; src++) {
    const dist = Array(m + 1).fill(-1);
    const prev = Array<{ p: number; q: number } | null>(m + 1).fill(null);
    dist[src] = 0;
    const queue: number[] = [src];
    let head = 0;
    while (head < queue.length) {
      const u = queue[head++];
      for (const edge of adj[u]) {
        if (dist[edge.to] === -1) {
          dist[edge.to] = dist[u] + 1;
          prev[edge.to] = { p: u, q: edge.qubit };
          queue.push(edge.to);
        }
      }
    }
    for (let dst = 0; dst <= m; dst++) {
      spDist[src][dst] = dist[dst];
      const path: number[] = [];
      let cur = dst;
      while (cur !== src && prev[cur]) {
        path.push(prev[cur]!.q);
        cur = prev[cur]!.p;
      }
      path.reverse();
      spQubits[src][dst] = path;
    }
  }

  return (defects: number[]): { corr: number[]; chains: RecoveryEdge[] } => {
    const corr = Array<number>(n).fill(0);
    const k = defects.length;
    if (k === 0) return { corr, chains: [] };

    type Pair = [number, number];
    const memo = new Map<number, { cost: number; pairs: Pair[] }>();
    memo.set(0, { cost: 0, pairs: [] });

    const solve = (mask: number): { cost: number; pairs: Pair[] } => {
      const cached = memo.get(mask);
      if (cached) return cached;

      const lsb = mask & -mask;
      const i = Math.clz32(lsb) ^ 31;
      const u = defects[i];

      // Option 1: match defect u to open boundary B
      const rem1 = solve(mask ^ lsb);
      let bestCost = spDist[u][B] + rem1.cost;
      let bestPairs: Pair[] = [[u, B], ...rem1.pairs];

      // Option 2: match defect u to partner defect v
      let rest = mask ^ lsb;
      while (rest !== 0) {
        const lsb2 = rest & -rest;
        const j = Math.clz32(lsb2) ^ 31;
        const v = defects[j];
        const rem2 = solve(mask ^ lsb ^ lsb2);
        const candCost = spDist[u][v] + rem2.cost;
        if (candCost < bestCost) {
          bestCost = candCost;
          bestPairs = [[u, v], ...rem2.pairs];
        }
        rest ^= lsb2;
      }

      const res = { cost: bestCost, pairs: bestPairs };
      memo.set(mask, res);
      return res;
    };

    const { pairs } = solve((1 << k) - 1);
    const chains: RecoveryEdge[] = [];

    for (const [u, v] of pairs) {
      const qPath = spQubits[u][v];
      const pts: [number, number][] = [[stabs[u].vr, stabs[u].vc]];
      for (const qIdx of qPath) {
        corr[qIdx] ^= 1;
        const qr = Math.floor(qIdx / d);
        const qc = qIdx % d;
        pts.push([qr, qc]);
      }
      if (v === B && qPath.length > 0) {
        const lastQ = qPath[qPath.length - 1];
        const qr = Math.floor(lastQ / d);
        const qc = lastQ % d;
        if (kind === 'Z') {
          pts.push([qr === 0 ? -0.45 : d - 0.55, qc]);
        } else {
          pts.push([qr, qc === 0 ? -0.45 : d - 0.55]);
        }
      } else if (v !== B) {
        pts.push([stabs[v].vr, stabs[v].vc]);
      }
      chains.push({ qubits: qPath, points: pts });
    }

    return { corr, chains };
  };
}

export function buildSurfaceGeometry(d: 3 | 5): SurfaceGeometry {
  const n = d * d;
  const qIdx = (r: number, c: number) => r * d + c;
  const zStabs: StabilizerDef[] = [];
  const xStabs: StabilizerDef[] = [];

  for (let pr = 0; pr < d - 1; pr++) {
    for (let pc = 0; pc < d - 1; pc++) {
      const qs = [qIdx(pr, pc), qIdx(pr, pc + 1), qIdx(pr + 1, pc), qIdx(pr + 1, pc + 1)];
      if ((pr + pc) % 2 === 0) {
        zStabs.push({
          id: `Z-${pr}-${pc}`,
          index: zStabs.length,
          kind: 'Z',
          qubits: qs,
          vr: pr + 0.5,
          vc: pc + 0.5,
          shape: 'square',
          anchorR: pr,
          anchorC: pc,
        });
      } else {
        xStabs.push({
          id: `X-${pr}-${pc}`,
          index: xStabs.length,
          kind: 'X',
          qubits: qs,
          vr: pr + 0.5,
          vc: pc + 0.5,
          shape: 'square',
          anchorR: pr,
          anchorC: pc,
        });
      }
    }
  }

  for (let pc = 0; pc < d - 1; pc += 2) {
    xStabs.push({
      id: `X-top-${pc}`,
      index: xStabs.length,
      kind: 'X',
      qubits: [qIdx(0, pc), qIdx(0, pc + 1)],
      vr: -0.28,
      vc: pc + 0.5,
      shape: 'top',
      anchorR: 0,
      anchorC: pc,
    });
  }
  for (let pc = 1; pc < d - 1; pc += 2) {
    xStabs.push({
      id: `X-bot-${pc}`,
      index: xStabs.length,
      kind: 'X',
      qubits: [qIdx(d - 1, pc), qIdx(d - 1, pc + 1)],
      vr: d - 1 + 0.28,
      vc: pc + 0.5,
      shape: 'bottom',
      anchorR: d - 1,
      anchorC: pc,
    });
  }
  for (let pr = 1; pr < d - 1; pr += 2) {
    zStabs.push({
      id: `Z-left-${pr}`,
      index: zStabs.length,
      kind: 'Z',
      qubits: [qIdx(pr, 0), qIdx(pr + 1, 0)],
      vr: pr + 0.5,
      vc: -0.28,
      shape: 'left',
      anchorR: pr,
      anchorC: 0,
    });
  }
  for (let pr = 0; pr < d - 1; pr += 2) {
    zStabs.push({
      id: `Z-right-${pr}`,
      index: zStabs.length,
      kind: 'Z',
      qubits: [qIdx(pr, d - 1), qIdx(pr + 1, d - 1)],
      vr: pr + 0.5,
      vc: d - 1 + 0.28,
      shape: 'right',
      anchorR: pr,
      anchorC: d - 1,
    });
  }

  const zLogical = Array.from({ length: d }, (_, k) => qIdx(0, k));
  const xLogical = Array.from({ length: d }, (_, k) => qIdx(k, 0));

  return {
    d,
    n,
    zStabs,
    xStabs,
    zLogical,
    xLogical,
    decodeZDefects: buildSyndromeDecoder(d, zStabs, 'Z'),
    decodeXDefects: buildSyndromeDecoder(d, xStabs, 'X'),
  };
}

function runSingleTrial(g: SurfaceGeometry, physErrorRate: number): boolean {
  const xe = Array.from({ length: g.n }, () => (Math.random() < physErrorRate ? 1 : 0));
  const defs = g.zStabs
    .filter((s) => s.qubits.reduce((acc, q) => acc ^ xe[q], 0) === 1)
    .map((s) => s.index);
  const { corr } = g.decodeZDefects(defs);
  let lp = 0;
  for (const q of g.zLogical) lp ^= xe[q] ^ corr[q];
  return lp === 1;
}

export function runSurfaceThresholdBenchmarkSync(
  physErrorRate: number,
  trials = 250,
): SurfaceBenchmarkResult {
  const geom3 = buildSurfaceGeometry(3);
  const geom5 = buildSurfaceGeometry(5);
  let fails3 = 0;
  let fails5 = 0;
  for (let t = 0; t < trials; t++) {
    if (runSingleTrial(geom3, physErrorRate)) fails3++;
    if (runSingleTrial(geom5, physErrorRate)) fails5++;
  }
  const rateD3 = fails3 / trials;
  const rateD5 = fails5 / trials;
  const lambda = rateD5 > 0 ? rateD3 / rateD5 : rateD3 > 0 ? Infinity : null;
  return { p: physErrorRate, rateD3, rateD5, lambda };
}

async function yieldToMainThread(): Promise<void> {
  const maybeScheduler = (
    globalThis as { scheduler?: { yield?: () => Promise<void> } }
  ).scheduler;
  if (typeof maybeScheduler?.yield === 'function') {
    await maybeScheduler.yield();
    return;
  }
  await new Promise<void>((resolve) => setTimeout(resolve, 0));
}

export async function runSurfaceThresholdBenchmarkAsync(
  physErrorRate: number,
  trials = 250,
  signal?: AbortSignal,
): Promise<SurfaceBenchmarkResult> {
  const geom3 = buildSurfaceGeometry(3);
  const geom5 = buildSurfaceGeometry(5);
  let fails3 = 0;
  let fails5 = 0;
  let deadline = performance.now() + 50;

  for (let t = 0; t < trials; t++) {
    if (signal?.aborted) {
      throw new DOMException('Benchmark aborted', 'AbortError');
    }
    if (runSingleTrial(geom3, physErrorRate)) fails3++;
    if (runSingleTrial(geom5, physErrorRate)) fails5++;
    if (performance.now() >= deadline) {
      await yieldToMainThread();
      deadline = performance.now() + 50;
    }
  }

  const rateD3 = fails3 / trials;
  const rateD5 = fails5 / trials;
  const lambda = rateD5 > 0 ? rateD3 / rateD5 : rateD3 > 0 ? Infinity : null;
  return { p: physErrorRate, rateD3, rateD5, lambda };
}
