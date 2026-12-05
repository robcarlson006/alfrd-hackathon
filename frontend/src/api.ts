import type { ConsoleApi } from './types';

export class ApiOfflineError extends Error {
  constructor() {
    super('The CloseOS API is unreachable.');
  }
}

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  let response: Response;
  try {
    response = await fetch(`/api${path}`, { cache: 'no-store', ...options });
  } catch (error) {
    if (error instanceof TypeError) throw new ApiOfflineError();
    throw error;
  }

  if (response.status === 503 && response.headers.get('X-CloseOS-Offline') === '1') {
    throw new ApiOfflineError();
  }

  if (!response.ok) {
    throw new Error(`The API returned HTTP ${response.status} for ${path.split('?')[0]}.`);
  }
  if (!response.headers.get('Content-Type')?.includes('application/json')) {
    throw new Error(`The API returned an unexpected response for ${path.split('?')[0]}.`);
  }
  return response.json() as Promise<T>;
}

function post<T>(path: string, data?: object, signal?: AbortSignal): Promise<T> {
  return request<T>(path, {
    method: 'POST',
    signal,
    ...(data && { headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) }),
  });
}

export const liveApi: ConsoleApi = {
  health: async () => {
    const result = await request<Awaited<ReturnType<ConsoleApi['health']>>>('/health', {
      signal: AbortSignal.timeout(5000),
    });
    if (result.status !== 'ok' || result.client !== 'larkhall' || typeof result.this_week_ingested !== 'boolean') {
      throw new Error('The API health response does not identify the Larkhall workspace.');
    }
    return result;
  },
  summary: (included) => request(`/close/summary?period=Q3&include_this_week=${included}`),
  evidence: (box, included, signal) => request(
    `/close/vat-box/${box}?period=Q3&include_this_week=${included}`, { signal },
  ),
  exceptions: (included) => request(`/exceptions?include_this_week=${included}`),
  decide: (id, decision) => post(`/exceptions/${encodeURIComponent(id)}/decide`, { decision }),
  ingest: () => post('/ingest/this-week'),
  alerts: () => request('/security/alerts'),
  profitToCash: () => request('/advise/profit-to-cash'),
  simulate: (input, signal) => post('/advise/steamline-sim', input, signal),
  audit: () => request('/audit-log'),
  briefing: () => post('/voice/briefing'),
};
