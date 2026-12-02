import { runSurfaceThresholdBenchmarkSync, type SurfaceBenchmarkResult } from '../utils/surfaceCodeMath';

interface WorkerRequest {
  id: number;
  physErrorRate: number;
  trials: number;
}

interface WorkerResponse {
  id: number;
  result: SurfaceBenchmarkResult;
}

self.addEventListener('message', (event: MessageEvent<WorkerRequest>) => {
  const { id, physErrorRate, trials } = event.data;
  const result = runSurfaceThresholdBenchmarkSync(physErrorRate, trials);
  const response: WorkerResponse = { id, result };
  self.postMessage(response);
});
