import type {
  ConsoleApi, PqcTamperResult, PqcVerifyResult, PracticeClient, PriceAuditLine, SignOffResult,
} from './types';

export class ApiOfflineError extends Error {
  constructor() {
    super('The CloseOS API is unreachable.');
  }
}

export class ApiHttpError extends Error {
  constructor(path: string, readonly status: number) {
    super(`The API returned HTTP ${status} for ${path.split('?')[0]}.`);
  }
}

async function requestResponse(path: string, options?: RequestInit): Promise<Response> {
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
    throw new ApiHttpError(path, response.status);
  }
  return response;
}

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const response = await requestResponse(path, options);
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

const workbookMime = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet';

export async function fetchWorkingPapers(): Promise<Blob> {
  const response = await requestResponse('/exports/working-papers.xlsx', {
    headers: { Accept: workbookMime },
  });
  const contentType = response.headers.get('Content-Type')?.split(';')[0].trim().toLowerCase();
  if (contentType !== workbookMime && contentType !== 'application/octet-stream') {
    throw new Error('The API did not return an Excel workbook.');
  }
  const workbook = await response.blob();
  const header = new Uint8Array(await workbook.slice(0, 4).arrayBuffer());
  if (header.length < 4 || header[0] !== 0x50 || header[1] !== 0x4b || header[2] !== 3 || header[3] !== 4) {
    throw new Error('The workbook download is incomplete or invalid.');
  }
  return workbook;
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null && !Array.isArray(value);
}

function readText(row: Record<string, unknown>, ...keys: string[]): string {
  for (const key of keys) {
    const value = row[key];
    if (typeof value === 'string' && value.trim()) return value.trim();
  }
  throw new Error(`A supplier price audit line is missing ${keys[0]}.`);
}

function readPrice(row: Record<string, unknown>, ...keys: string[]): string {
  const amount = readText(row, ...keys);
  if (!/^-?\d+(\.\d+)?$/.test(amount)) throw new Error('The API returned an invalid price audit amount.');
  return amount;
}

function parsePriceAuditLine(value: unknown): PriceAuditLine {
  if (!isRecord(value)) throw new Error('The API returned an invalid supplier price audit line.');
  const variance = readPrice(value, 'variance_gbp', 'unit_variance_gbp', 'variance');
  const status = typeof value.status === 'string' ? value.status.trim().toLowerCase() : undefined;
  if (status && status !== 'pass' && status !== 'overcharge' && status !== 'overcharged') {
    throw new Error('The API returned an unknown supplier price audit status.');
  }
  return {
    supplier: readText(value, 'supplier', 'supplier_name'),
    invoiceId: readText(value, 'invoice_id', 'invoice_number'),
    description: readText(value, 'line_description', 'description', 'item'),
    agreedUnitPrice: readPrice(value, 'agreed_unit_price_gbp', 'agreed_unit_price', 'expected_unit_price_gbp'),
    billedUnitPrice: readPrice(value, 'billed_unit_price_gbp', 'billed_unit_price', 'actual_unit_price_gbp'),
    variance,
    overcharge: status ? status !== 'pass' : !variance.startsWith('-') && /[1-9]/.test(variance),
  };
}

export async function fetchPriceAudit(signal?: AbortSignal): Promise<PriceAuditLine[]> {
  const payload = await request<unknown>('/security/price-audit', { signal });
  const lines = isRecord(payload) ? payload.lines ?? payload.rows : payload;
  if (!Array.isArray(lines)) throw new Error('The API did not return a supplier price audit list.');
  return lines.map(parsePriceAuditLine);
}

export function signOffAudit(
  reviewer = 'Fiona Keane, ACA (Engagement Partner)',
  note?: string,
): Promise<SignOffResult> {
  return post<SignOffResult>('/audit/sign-off', note ? { reviewer, note } : { reviewer });
}

export function verifyPqc(): Promise<PqcVerifyResult> {
  return post<PqcVerifyResult>('/audit/verify-pqc');
}

export function tamperTestPqc(): Promise<PqcTamperResult> {
  return post<PqcTamperResult>('/audit/tamper-test');
}

export async function fetchPqcBundle(): Promise<Blob> {
  const response = await requestResponse('/audit/pqc-bundle.json', {
    headers: { Accept: 'application/json' },
  });
  return response.blob();
}

function practiceClient(value: unknown): PracticeClient {
  if (!isRecord(value)) throw new Error('The API returned an invalid practice client.');
  const id = value.client_id ?? value.client_slug ?? value.id ?? value.slug;
  const name = value.client_name ?? value.name ?? value.client;
  const deadline = value.next_hmrc_deadline ?? value.next_deadline ?? value.deadline ?? value.due_date ?? null;
  const obligation = value.obligation ?? value.deadline_type;
  const riskValue = value.risk_level ?? value.risk;
  const risk = typeof riskValue === 'string' ? riskValue.trim().toLowerCase() : undefined;
  const date = typeof deadline === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(deadline)
    ? new Date(deadline) : undefined;

  if (typeof name !== 'string' || !name.trim() || (deadline !== null && (
    !date || Number.isNaN(date.getTime()) || !date.toISOString().startsWith(deadline as string)
  ))) {
    throw new Error('The API returned an invalid practice client name or deadline.');
  }
  if (risk !== 'critical' && risk !== 'high' && risk !== 'medium' && risk !== 'low') {
    throw new Error('The API returned an invalid practice risk level.');
  }
  return {
    id: typeof id === 'string' && id.trim() ? id.trim() : name.trim(),
    name: name.trim(),
    deadline: date ? date.toISOString().slice(0, 10) : null,
    obligation: typeof obligation === 'string' && obligation.trim() ? obligation.trim() : undefined,
    risk,
  };
}

export async function fetchPracticeQueue(signal?: AbortSignal): Promise<PracticeClient[]> {
  const payload = await request<unknown>('/practice/queue', { signal });
  const clients = isRecord(payload) ? payload.clients ?? payload.queue : payload;
  if (!Array.isArray(clients)) throw new Error('The API did not return a practice queue.');
  return clients.map(practiceClient);
}

export type VoiceSession = { id: string; token?: string; greeting?: string; expiresAt?: string };
export type VoiceFact = { label: string; value: string; source?: string };
export type VoiceSpeech = { provider?: string; audioBase64?: string; mimeType: string; audioUrl?: string };
export type VoiceAnswer = {
  transcript: string;
  answer: string;
  scope: { clientId?: string; period?: string };
  facts: VoiceFact[];
  findingRefs: string[];
  evidenceRefs: string[];
  uncertainties: string[];
  followUp?: string;
  clarification: boolean;
  speech?: VoiceSpeech;
};

function optionalText(row: Record<string, unknown>, ...keys: string[]): string | undefined {
  for (const key of keys) {
    const value = row[key];
    if (typeof value === 'string' && value.trim()) return value.trim();
  }
  return undefined;
}

function scalarText(value: unknown): string | undefined {
  if (typeof value === 'string') return value.trim() || undefined;
  if (typeof value === 'boolean' || typeof value === 'bigint') return String(value);
  // Numbers are shown as received; the voice panel never does arithmetic on them.
  if (typeof value === 'number' && Number.isFinite(value)) return String(value);
  return undefined;
}

function voiceRef(value: unknown): string | undefined {
  const text = scalarText(value);
  if (text) return text;
  if (!isRecord(value)) return undefined;
  const id = optionalText(value, 'id', 'finding_id', 'evidence_id', 'record_id', 'ref');
  const file = optionalText(value, 'source_file', 'file');
  const row = scalarText(value.source_row ?? value.row ?? value.page);
  const location = file && row ? `${file} · ${row}` : file;
  return id && location ? `${id} (${location})` : id ?? location;
}

function voiceList(value: unknown, read: (item: unknown) => string | undefined): string[] {
  return Array.isArray(value) ? value.map(read).filter((item): item is string => Boolean(item)) : [];
}

function voiceFact(value: unknown): VoiceFact | undefined {
  if (!isRecord(value)) return undefined;
  const label = optionalText(value, 'label', 'name', 'key');
  const text = scalarText(value.value);
  return label && text ? { label, value: text, source: optionalText(value, 'source') } : undefined;
}

function parseVoiceAnswer(payload: unknown): VoiceAnswer {
  if (!isRecord(payload)) throw new Error('The voice service returned an invalid answer.');
  const answer = optionalText(payload, 'answer_text', 'answer', 'text');
  if (!answer) throw new Error('The voice service returned no answer text.');
  const scope = isRecord(payload.scope) ? payload.scope : {};
  const speech = isRecord(payload.speech) ? payload.speech : undefined;
  const audioBase64 = speech && optionalText(speech, 'audio_base64');
  const audioUrl = speech && optionalText(speech, 'audio_url');
  return {
    transcript: optionalText(payload, 'transcript') ?? '',
    answer,
    scope: { clientId: optionalText(scope, 'client_id', 'client'), period: optionalText(scope, 'period') },
    facts: Array.isArray(payload.facts)
      ? payload.facts.map(voiceFact).filter((item): item is VoiceFact => Boolean(item)) : [],
    findingRefs: voiceList(payload.finding_refs, voiceRef),
    evidenceRefs: voiceList(payload.evidence_refs, voiceRef),
    uncertainties: voiceList(payload.uncertainties, scalarText),
    followUp: optionalText(payload, 'suggested_follow_up', 'follow_up'),
    clarification: payload.needs_clarification === true || payload.clarification_required === true
      || optionalText(payload, 'intent', 'status')?.toLowerCase() === 'clarification',
    speech: speech && {
      provider: optionalText(speech, 'provider'),
      audioBase64: audioBase64 && /^[A-Za-z0-9+/=\s]+$/.test(audioBase64) ? audioBase64.replace(/\s/g, '') : undefined,
      mimeType: optionalText(speech, 'mime_type', 'content_type') ?? 'audio/mpeg',
      audioUrl: audioUrl && /^(https:|\/)/.test(audioUrl) ? audioUrl : undefined,
    },
  };
}

function voiceHeaders(session: VoiceSession, json = true): HeadersInit {
  return {
    ...(json && { 'Content-Type': 'application/json' }),
    ...(session.token && { Authorization: `Bearer ${session.token}` }),
  };
}

export async function createVoiceSession(signal?: AbortSignal): Promise<VoiceSession> {
  const payload = await post<unknown>('/voice/sessions', { channel: 'browser' }, signal);
  const id = isRecord(payload) ? optionalText(payload, 'session_id', 'id') : undefined;
  if (!isRecord(payload) || !id) throw new Error('The voice service did not start a session.');
  return {
    id,
    token: optionalText(payload, 'session_token', 'token', 'access_token'),
    greeting: optionalText(payload, 'greeting', 'message'),
    expiresAt: optionalText(payload, 'expires_at'),
  };
}

export async function queryVoice(session: VoiceSession, transcript: string, signal?: AbortSignal): Promise<VoiceAnswer> {
  return parseVoiceAnswer(await request<unknown>('/voice/query', {
    method: 'POST',
    signal,
    headers: voiceHeaders(session),
    body: JSON.stringify({ session_id: session.id, transcript }),
  }));
}

export async function askVoice(session: VoiceSession, audio: Blob, signal?: AbortSignal): Promise<VoiceAnswer> {
  const form = new FormData();
  form.append('session_id', session.id);
  const extension = audio.type.includes('ogg') ? 'ogg' : audio.type.includes('mp4') ? 'm4a' : 'webm';
  form.append('audio', audio, `question.${extension}`);
  return parseVoiceAnswer(await request<unknown>('/voice/ask', {
    method: 'POST', signal, headers: voiceHeaders(session, false), body: form,
  }));
}

export async function endVoiceSession(session: VoiceSession): Promise<void> {
  await requestResponse(`/voice/sessions/${encodeURIComponent(session.id)}/end`, {
    method: 'POST', keepalive: true, headers: voiceHeaders(session),
  });
}
