import { describe, expect, it } from 'vitest';
import {
  buildSurfaceGeometry,
  runSurfaceThresholdBenchmarkAsync,
} from '../surfaceCodeMath';

describe('surfaceCodeMath MWPM decoder & benchmark', () => {
  it('corrects any weight-1 X or Z physical fault on distance-3 and distance-5 codes', () => {
    for (const d of [3, 5] as const) {
      const g = buildSurfaceGeometry(d);
      for (let q = 0; q < g.n; q++) {
        const xe = Array<number>(g.n).fill(0);
        xe[q] = 1;
        const zDefs = g.zStabs
          .filter((s) => s.qubits.reduce((acc, qi) => acc ^ xe[qi], 0) === 1)
          .map((s) => s.index);
        const { corr: corrX } = g.decodeZDefects(zDefs);
        let logicalXParity = 0;
        for (const lq of g.zLogical) logicalXParity ^= xe[lq] ^ corrX[lq];
        expect(logicalXParity).toBe(0);

        const ze = Array<number>(g.n).fill(0);
        ze[q] = 1;
        const xDefs = g.xStabs
          .filter((s) => s.qubits.reduce((acc, qi) => acc ^ ze[qi], 0) === 1)
          .map((s) => s.index);
        const { corr: corrZ } = g.decodeXDefects(xDefs);
        let logicalZParity = 0;
        for (const lq of g.xLogical) logicalZParity ^= ze[lq] ^ corrZ[lq];
        expect(logicalZParity).toBe(0);
      }
    }
  });

  it('detects weight-2 logical failure on distance-3 (t=1) and runs async yield benchmark cleanly', async () => {
    const g3 = buildSurfaceGeometry(3);
    // Inject weight-2 vertical X faults on q0 and q3 (col 0): single defect at Z-left-1 -> MWPM closes via q6 causing X_L
    const xe = Array<number>(g3.n).fill(0);
    xe[0] = 1;
    xe[3] = 1;
    const zDefs = g3.zStabs
      .filter((s) => s.qubits.reduce((acc, qi) => acc ^ xe[qi], 0) === 1)
      .map((s) => s.index);
    const { corr } = g3.decodeZDefects(zDefs);
    let lp = 0;
    for (const lq of g3.zLogical) lp ^= xe[lq] ^ corr[lq];
    expect(lp).toBe(1);

    const bench = await runSurfaceThresholdBenchmarkAsync(0.03, 25);
    expect(bench.p).toBe(0.03);
    expect(bench.rateD3).toBeGreaterThanOrEqual(0);
    expect(bench.rateD5).toBeGreaterThanOrEqual(0);
  });
});
