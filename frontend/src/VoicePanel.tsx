import { Mic, PhoneOff, Send, Square, Volume2, VolumeX, X } from 'lucide-react';
import { useCallback, useEffect, useRef, useState } from 'react';
import type { FormEvent } from 'react';
import {
  ApiHttpError, ApiOfflineError, askVoice, createVoiceSession, endVoiceSession, queryVoice,
} from './api';
import type { VoiceAnswer, VoiceSession } from './api';
import { Badge, Loading } from './ui';

type Status = 'connecting' | 'idle' | 'listening' | 'processing' | 'speaking' | 'ended' | 'unavailable';
type Turn = { id: number; sessionId: string; question: string; answer?: VoiceAnswer; error?: string };

const statusLabel: Record<Status, string> = {
  connecting: 'Starting session', idle: 'Ready', listening: 'Microphone on', processing: 'Retrieving answer',
  speaking: 'Speaking', ended: 'Session ended', unavailable: 'Unavailable',
};
const statusTone: Record<Status, 'matched' | 'warning' | 'mismatch' | 'neutral'> = {
  connecting: 'neutral', idle: 'matched', listening: 'mismatch', processing: 'neutral',
  speaking: 'matched', ended: 'neutral', unavailable: 'warning',
};
const MAX_RECORDING_MS = 30_000;

function safeMessage(error: unknown): { text: string; fatal: boolean } {
  if (error instanceof ApiOfflineError) return { text: 'The CloseOS API is unreachable. No answer was generated.', fatal: true };
  if (error instanceof ApiHttpError) {
    if (error.status === 401 || error.status === 403) {
      return { text: 'This session is not authorised. No client information was disclosed.', fatal: true };
    }
    if (error.status === 404 || error.status === 410) return { text: 'The voice session has expired or the voice service is not available.', fatal: true };
    if (error.status === 422) return { text: 'The question could not be understood. Try again or type it.', fatal: false };
  }
  return { text: 'The voice service is unavailable. No answer was generated.', fatal: false };
}

function recorderMime(): string | undefined {
  if (typeof MediaRecorder === 'undefined') return undefined;
  return ['audio/webm;codecs=opus', 'audio/webm', 'audio/ogg;codecs=opus', 'audio/mp4']
    .find(type => MediaRecorder.isTypeSupported(type));
}

function RefList({ title, refs }: { title: string; refs: string[] }) {
  if (!refs.length) return null;
  return (
    <div>
      <h3 style={{ fontSize: 12, marginTop: 10 }}>{title}</h3>
      <ul style={{ margin: '4px 0 0', paddingLeft: 18, fontSize: 12 }}>
        {refs.map((ref, index) => <li key={`${ref}-${index}`} className="num" style={{ overflowWrap: 'anywhere' }}>{ref}</li>)}
      </ul>
    </div>
  );
}

function AnswerCard({ turn, onFollowUp, disabled }: { turn: Turn; onFollowUp: (text: string) => void; disabled: boolean }) {
  const { answer } = turn;
  return (
    <article className="panel evidence-record" aria-label="Voice exchange">
      <p style={{ fontSize: 12, color: 'var(--ink-secondary)' }}>You asked</p>
      <p>{turn.question || <em>Transcript pending…</em>}</p>
      {turn.error && <p role="alert" style={{ marginTop: 10, color: 'var(--status-crimson)', fontSize: 13 }}>{turn.error}</p>}
      {!answer && !turn.error && <Loading label="Retrieving from CloseOS…" />}
      {answer && <>
        <div className="evidence-meta" style={{ marginTop: 10 }}>
          {answer.scope.clientId && <Badge>{answer.scope.clientId}</Badge>}
          {answer.scope.period && <Badge>{answer.scope.period}</Badge>}
          {answer.clarification && <Badge tone="warning">Clarification needed</Badge>}
        </div>
        <blockquote>{answer.answer}</blockquote>
        {answer.facts.length > 0 && (
          <dl className="source-data">
            {answer.facts.map((fact, index) => (
              <div key={`${fact.label}-${index}`} style={{ gridColumn: '1 / -1' }}>
                <dt>{fact.label}{fact.source && ` · ${fact.source}`}</dt>
                <dd className="num">{fact.value}</dd>
              </div>
            ))}
          </dl>
        )}
        <RefList title="Finding references" refs={answer.findingRefs} />
        <RefList title="Evidence references" refs={answer.evidenceRefs} />
        {answer.uncertainties.length > 0 && <RefList title="Uncertain or unavailable" refs={answer.uncertainties} />}
        {answer.followUp && (
          <button type="button" className="button button-small" style={{ marginTop: 10 }} disabled={disabled}
            onClick={() => onFollowUp(answer.followUp as string)}>{answer.followUp}</button>
        )}
      </>}
    </article>
  );
}

export function VoicePanel({ offline, onClose }: { offline: boolean; onClose: () => void }) {
  const dialog = useRef<HTMLDialogElement>(null);
  const [session, setSession] = useState<VoiceSession>();
  const [status, setStatus] = useState<Status>(offline ? 'unavailable' : 'connecting');
  const [notice, setNotice] = useState(offline ? 'Voice needs the live CloseOS API. The offline demo never generates spoken answers.' : '');
  const [turns, setTurns] = useState<Turn[]>([]);
  const [typed, setTyped] = useState('');
  const [muted, setMuted] = useState(false);
  const [attempt, setAttempt] = useState(0);
  const sessionRef = useRef<VoiceSession | undefined>(undefined);
  const recorder = useRef<MediaRecorder | undefined>(undefined);
  const stream = useRef<MediaStream | undefined>(undefined);
  const audio = useRef<HTMLAudioElement | undefined>(undefined);
  const mutedRef = useRef(muted);
  const utteranceRef = useRef<SpeechSynthesisUtterance | undefined>(undefined);
  const nextId = useRef(0);
  const canRecord = typeof navigator !== 'undefined' && Boolean(navigator.mediaDevices?.getUserMedia) && Boolean(recorderMime());

  useEffect(() => {
    const element = dialog.current;
    element?.showModal();
    return () => { element?.close(); };
  }, []);

  const stopSpeaking = useCallback(() => {
    audio.current?.pause();
    audio.current = undefined;
    if (utteranceRef.current) {
      utteranceRef.current = undefined;
      window.speechSynthesis.cancel();
    }
  }, []);

  const releaseMic = useCallback(() => {
    if (recorder.current?.state === 'recording') {
      recorder.current.ondataavailable = null;
      recorder.current.onstop = null;
      recorder.current.stop();
    }
    recorder.current = undefined;
    stream.current?.getTracks().forEach(track => track.stop());
    stream.current = undefined;
  }, []);

  useEffect(() => {
    if (offline) return;
    const controller = new AbortController();
    setStatus('connecting');
    setNotice('');
    createVoiceSession(controller.signal).then(created => {
      if (controller.signal.aborted) {
        void endVoiceSession(created).catch(() => undefined);
        return;
      }
      sessionRef.current = created;
      setSession(created);
      setStatus('idle');
      if (created.greeting) setNotice(created.greeting);
    }, error => {
      if (controller.signal.aborted) return;
      setStatus('unavailable');
      setNotice(safeMessage(error).text);
    });
    return () => {
      controller.abort();
      const active = sessionRef.current;
      sessionRef.current = undefined;
      if (active) void endVoiceSession(active).catch(() => undefined);
    };
  }, [offline, attempt]);

  useEffect(() => () => { releaseMic(); stopSpeaking(); }, [releaseMic, stopSpeaking]);
  useEffect(() => {
    mutedRef.current = muted;
    if (muted) stopSpeaking();
  }, [muted, stopSpeaking]);

  const speakWithBrowser = useCallback((text: string) => {
    const voices = 'speechSynthesis' in window ? window.speechSynthesis.getVoices().filter(voice => voice.localService) : [];
    const voice = voices.find(option => option.lang === 'en-GB') ?? voices.find(option => option.lang.startsWith('en'));
    if (!voice) {
      setStatus('idle');
      setNotice('No on-device voice is available. Read the answer below.');
      return;
    }
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.voice = voice;
    utterance.lang = voice.lang;
    utterance.onend = utterance.onerror = () => {
      if (utteranceRef.current === utterance) utteranceRef.current = undefined;
      setStatus(current => current === 'speaking' ? 'idle' : current);
    };
    utteranceRef.current = utterance;
    setStatus('speaking');
    window.speechSynthesis.speak(utterance);
  }, []);

  const speak = useCallback((answer: VoiceAnswer) => {
    stopSpeaking();
    if (mutedRef.current) { setStatus('idle'); return; }
    const speech = answer.speech;
    const source = speech?.audioBase64 ? `data:${speech.mimeType};base64,${speech.audioBase64}` : speech?.audioUrl;
    if (!source) { speakWithBrowser(answer.answer); return; }
    const player = new Audio(source);
    audio.current = player;
    const done = () => setStatus(current => current === 'speaking' ? 'idle' : current);
    player.onended = done;
    player.onerror = () => { if (audio.current === player) speakWithBrowser(answer.answer); };
    setStatus('speaking');
    player.play().catch(() => { if (audio.current === player) speakWithBrowser(answer.answer); });
  }, [speakWithBrowser, stopSpeaking]);

  const submit = useCallback(async (question: string | Blob) => {
    const active = sessionRef.current;
    if (!active) return;
    stopSpeaking();
    const id = nextId.current++;
    setTurns(previous => [...previous, { id, sessionId: active.id, question: typeof question === 'string' ? question : '' }]);
    setStatus('processing');
    setNotice('');
    try {
      const answer = typeof question === 'string' ? await queryVoice(active, question) : await askVoice(active, question);
      if (sessionRef.current !== active) return;
      setTurns(previous => previous.map(turn => turn.id === id
        ? { ...turn, question: answer.transcript || turn.question, answer } : turn));
      speak(answer);
    } catch (error) {
      if (sessionRef.current !== active) return;
      const { text, fatal } = safeMessage(error);
      setTurns(previous => previous.map(turn => turn.id === id
        ? { ...turn, question: turn.question || 'Spoken question', error: text } : turn));
      if (fatal) {
        sessionRef.current = undefined;
        setSession(undefined);
        setStatus('unavailable');
      } else {
        setStatus('idle');
      }
    }
  }, [speak, stopSpeaking]);

  async function startRecording() {
    const mimeType = recorderMime();
    const active = sessionRef.current;
    if (!mimeType || !active) return;
    stopSpeaking();
    let media: MediaStream;
    try {
      media = await navigator.mediaDevices.getUserMedia({ audio: true });
    } catch {
      if (sessionRef.current === active) setNotice('Microphone access was not granted. Type your question instead.');
      return;
    }
    if (sessionRef.current !== active) {
      media.getTracks().forEach(track => track.stop());
      return;
    }
    stream.current = media;
    const chunks: Blob[] = [];
    const next = new MediaRecorder(media, { mimeType });
    recorder.current = next;
    const timer = window.setTimeout(() => { if (next.state === 'recording') next.stop(); }, MAX_RECORDING_MS);
    next.ondataavailable = event => { if (event.data.size) chunks.push(event.data); };
    next.onstop = () => {
      window.clearTimeout(timer);
      media.getTracks().forEach(track => track.stop());
      stream.current = undefined;
      recorder.current = undefined;
      const blob = new Blob(chunks, { type: mimeType.split(';')[0] });
      if (blob.size) void submit(blob);
      else setStatus('idle');
    };
    next.start();
    setStatus('listening');
  }

  function stopRecording() {
    if (recorder.current?.state === 'recording') recorder.current.stop();
  }

  function sendTyped(event: FormEvent) {
    event.preventDefault();
    const text = typed.trim();
    if (!text) return;
    setTyped('');
    void submit(text);
  }

  async function endSession() {
    releaseMic();
    stopSpeaking();
    const active = sessionRef.current;
    sessionRef.current = undefined;
    setSession(undefined);
    setStatus('ended');
    if (!active) return;
    try {
      await endVoiceSession(active);
      setNotice('Session ended. The transcript below stays on this screen only.');
    } catch {
      setNotice('Session closed locally; the server will expire it.');
    }
  }

  const live = Boolean(session) && status !== 'ended' && status !== 'unavailable';
  const busy = status === 'processing' || status === 'connecting';
  return (
    <dialog className="drawer" ref={dialog} aria-labelledby="voice-title" style={{ width: 'min(100%, 440px)' }}
      onCancel={event => { event.preventDefault(); onClose(); }}
      onClick={event => { if (event.target === event.currentTarget) onClose(); }}>
      <article className="drawer-body">
        <header className="drawer-header">
          <div>
            <h2 id="voice-title">Talk to CloseOS</h2>
            <p>Browser voice session · read-only answers grounded in CloseOS data</p>
          </div>
          <button type="button" className="button icon-button" aria-label="Close voice panel" onClick={onClose} autoFocus>
            <X size={18} aria-hidden="true" />
          </button>
        </header>
        <div className="drawer-content">
          <div className="panel" style={{ display: 'flex', gap: 8, alignItems: 'center', flexWrap: 'wrap', padding: 12 }}>
            <span role="status" aria-live="polite"><Badge tone={statusTone[status]}>
              {status === 'listening' && <Mic size={12} aria-hidden="true" />} {statusLabel[status]}
            </Badge></span>
            <span style={{ marginLeft: 'auto', display: 'flex', gap: 6 }}>
              <button type="button" className="button button-small" aria-pressed={muted} onClick={() => setMuted(value => !value)}>
                {muted ? <VolumeX size={13} aria-hidden="true" /> : <Volume2 size={13} aria-hidden="true" />}{muted ? 'Unmute' : 'Mute'}
              </button>
              {live && <button type="button" className="button button-small" onClick={() => { void endSession(); }}>
                <PhoneOff size={13} aria-hidden="true" />End session
              </button>}
              {!offline && (status === 'ended' || status === 'unavailable') && (
                <button type="button" className="button button-small" onClick={() => setAttempt(value => value + 1)}>New session</button>
              )}
            </span>
          </div>
          {notice && <p className="notice" style={{ margin: 0 }}>{notice}</p>}
          {status === 'connecting' && <Loading label="Starting voice session…" />}
          {live && (
            <div className="panel" style={{ display: 'grid', gap: 10, padding: 12 }}>
              {canRecord ? (
                status === 'listening'
                  ? <button type="button" className="button" onClick={stopRecording}><Square size={14} aria-hidden="true" />Stop and send</button>
                  : <button type="button" className="button primary" disabled={busy} onClick={() => { void startRecording(); }}>
                    <Mic size={14} aria-hidden="true" />Speak a question
                  </button>
              ) : <p style={{ fontSize: 12, color: 'var(--ink-secondary)' }}>Voice recording is not supported in this browser. Type your question.</p>}
              <form onSubmit={sendTyped} style={{ display: 'flex', gap: 6 }}>
                <label htmlFor="voice-typed" className="sr-only">Type a question</label>
                <input id="voice-typed" value={typed} onChange={event => setTyped(event.target.value)} maxLength={500}
                  placeholder="e.g. Why isn't Larkhall ready to file?" autoComplete="off" disabled={busy || status === 'listening'}
                  style={{ flex: 1, minWidth: 0, padding: '6px 9px', border: '1px solid var(--border-strong)', borderRadius: 'var(--radius-md)', background: 'var(--bg-surface)' }} />
                <button type="submit" className="button" disabled={busy || status === 'listening' || !typed.trim()}>
                  <Send size={14} aria-hidden="true" />Ask
                </button>
              </form>
            </div>
          )}
          {turns.length > 0 && <h3 style={{ marginTop: 4 }}>Transcript</h3>}
          {turns.map(turn => <AnswerCard key={turn.id} turn={turn} disabled={!live || busy || status === 'listening' || turn.sessionId !== session?.id} onFollowUp={text => { void submit(text); }} />)}
          {!turns.length && live && (
            <p className="empty-state">Ask about a client, period, finding or source record. Voice cannot change figures, findings or filing status.</p>
          )}
        </div>
      </article>
    </dialog>
  );
}
