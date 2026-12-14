import React, { useEffect, useRef, useState } from 'react';
import { useSearchParams } from 'react-router-dom';
import {
  AlertCircle,
  BookMarked,
  ExternalLink,
  Languages,
  Loader2,
  Mic,
  PlusCircle,
  Send,
  Sparkles,
  Volume2,
} from 'lucide-react';
import { api } from '../services/api';
import { useAuth } from '../context/AuthContext';
import { useSpeechRecognition, useSpeechSynthesis } from '../hooks/useSpeech';
import type {
  AIStatus,
  ChatMessage,
  ChatSession,
  DestinationSummary,
} from '../types';

const DEFAULT_SUGGESTIONS = [
  'Who built Hampi and why is it historically important?',
  'Explain the architecture of the Belur Chennakeshava Temple.',
  'Create a two-hour walking tour of the Taj Mahal.',
  'Compare the rock-cut caves of Ajanta and Ellora.',
  'Explain the history of Badami Cave Temples in simple English.',
];

const renderInlineBold = (text: string): React.ReactNode[] => {
  const parts = text.split(/(\*\*[^*]+\*\*)/g);
  return parts.map((part, i) =>
    part.startsWith('**') && part.endsWith('**') ? (
      <strong key={i} className="font-semibold text-[#231F1B]">
        {part.slice(2, -2)}
      </strong>
    ) : (
      <React.Fragment key={i}>{part}</React.Fragment>
    )
  );
};

const FormattedMessage: React.FC<{ content: string; isUser: boolean }> = ({
  content,
  isUser,
}) => {
  if (isUser) {
    return <div className="whitespace-pre-wrap">{content}</div>;
  }
  const lines = content.split('\n');
  return (
    <div className="space-y-1.5">
      {lines.map((line, idx) => {
        const trimmed = line.trim();
        if (!trimmed) return <div key={idx} className="h-1" />;
        if (trimmed.startsWith('### ')) {
          return (
            <h4
              key={idx}
              className="font-serif-display text-lg font-bold text-[#A64B2A] pt-1"
            >
              {trimmed.slice(4)}
            </h4>
          );
        }
        if (trimmed.startsWith('- ') || /^\d+\.\s/.test(trimmed)) {
          return (
            <div key={idx} className="flex gap-2 pl-1">
              <span className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-[#B8862D]" />
              <span>{renderInlineBold(trimmed.replace(/^-\s*/, ''))}</span>
            </div>
          );
        }
        return <p key={idx}>{renderInlineBold(trimmed)}</p>;
      })}
    </div>
  );
};

export const AIGuidePage: React.FC = () => {
  const [searchParams] = useSearchParams();
  const initialDestId = searchParams.get('destinationId')
    ? Number(searchParams.get('destinationId'))
    : null;

  const { user } = useAuth();
  const [aiStatus, setAiStatus] = useState<AIStatus | null>(null);
  const [destinations, setDestinations] = useState<DestinationSummary[]>([]);
  const [selectedDestId, setSelectedDestId] = useState<number | null>(initialDestId);
  const [language, setLanguage] = useState<string>(user?.preferred_language || 'English');
  const [sessions, setSessions] = useState<ChatSession[]>([]);
  const [sessionId, setSessionId] = useState<number | null>(null);
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [suggestions, setSuggestions] = useState<string[]>(DEFAULT_SUGGESTIONS);
  const [input, setInput] = useState('');
  const [sending, setSending] = useState(false);
  const [error, setError] = useState('');
  const [setupNotice, setSetupNotice] = useState<string | null>(null);

  const chatEndRef = useRef<HTMLDivElement | null>(null);
  const { isSupported: ttsSupported, speak, stop } = useSpeechSynthesis();
  const {
    isSupported: sttSupported,
    listening,
    startListening,
  } = useSpeechRecognition((transcript) => {
    setInput((prev) => (prev ? `${prev} ${transcript}` : transcript));
  });

  useEffect(() => {
    api.getAiStatus().then((st) => {
      setAiStatus(st);
      if (st.setup_notice) setSetupNotice(st.setup_notice);
    }).catch(() => {});

    api.listDestinations({ page_size: 30, sort: 'name' }).then((res) => {
      setDestinations(res.items);
    }).catch(() => {});
  }, []);

  useEffect(() => {
    if (user) {
      if (user.preferred_language) setLanguage(user.preferred_language);
      api.listChatSessions().then(setSessions).catch(() => {});
    }
  }, [user]);

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, sending]);

  const sendMessage = async (textToSend?: string) => {
    const query = (textToSend ?? input).trim();
    if (!query || sending) return;

    setError('');
    setInput('');
    const optimisticUser: ChatMessage = {
      id: Date.now(),
      role: 'user',
      content: query,
      references: [],
      mode: 'user',
      created_at: new Date().toISOString(),
    };
    setMessages((prev) => [...prev, optimisticUser]);
    setSending(true);

    try {
      const res = await api.chatWithAi({
        message: query,
        session_id: sessionId,
        destination_id: selectedDestId,
        language,
      });
      setSessionId(res.session_id);
      setMessages((prev) => [...prev, res.reply]);
      if (res.suggested_questions?.length) {
        setSuggestions(res.suggested_questions);
      }
      if (res.setup_notice) {
        setSetupNotice(res.setup_notice);
      }
      if (user) {
        api.listChatSessions().then(setSessions).catch(() => {});
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unable to reach AI Heritage Guide.');
    } finally {
      setSending(false);
    }
  };

  const loadSession = async (id: number) => {
    try {
      const sess = await api.getChatSession(id);
      setSessionId(sess.id);
      setSelectedDestId(sess.destination_id || null);
      setLanguage(sess.language || 'English');
      setMessages(sess.messages || []);
      stop();
    } catch {
      setError('Could not load conversation history.');
    }
  };

  const startNewChat = () => {
    setSessionId(null);
    setMessages([]);
    setSuggestions(DEFAULT_SUGGESTIONS);
    setError('');
    stop();
  };

  return (
    <div className="mx-auto max-w-7xl px-4 py-8 sm:px-6 lg:px-8">
      {/* Header & Status Banner */}
      <div className="flex flex-wrap items-center justify-between gap-4 border-b border-[#E6DCCB] pb-6">
        <div>
          <p className="text-xs font-bold uppercase tracking-widest text-[#B8862D]">
            Conversational Historian &amp; Tour Guide
          </p>
          <h1 className="mt-1 font-serif-display text-3xl font-bold text-[#231F1B] sm:text-4xl">
            AI Heritage Guide
          </h1>
        </div>

        <div className="flex flex-wrap items-center gap-3">
          <div className="flex items-center gap-2 rounded-xl border border-[#DCD0BC] bg-white px-3 py-2">
            <select
              aria-label="Select monument focus"
              value={selectedDestId ?? ''}
              onChange={(e) => setSelectedDestId(e.target.value ? Number(e.target.value) : null)}
              className="bg-transparent text-xs font-medium text-[#231F1B] focus:outline-none"
            >
              <option value="">All India Heritage</option>
              {destinations.map((d) => (
                <option key={d.id} value={d.id}>
                  Focus: {d.name}
                </option>
              ))}
            </select>
          </div>

          <div className="flex items-center gap-2 rounded-xl border border-[#DCD0BC] bg-white px-3 py-2">
            <Languages className="h-4 w-4 text-[#B8862D]" />
            <select
              aria-label="Select response language"
              value={language}
              onChange={(e) => setLanguage(e.target.value)}
              className="bg-transparent text-xs font-medium text-[#231F1B] focus:outline-none"
            >
              {(aiStatus?.supported_languages || ['English', 'Hindi', 'Kannada', 'Tamil', 'Telugu', 'Marathi']).map(
                (lang) => (
                  <option key={lang} value={lang}>
                    {lang}
                  </option>
                )
              )}
            </select>
          </div>
        </div>
      </div>

      {setupNotice && (
        <div className="mt-4 flex items-start gap-3 rounded-2xl border border-[#B8862D]/40 bg-[#F5EBD6]/70 px-4 py-3 text-xs text-[#5E544A]">
          <AlertCircle className="mt-0.5 h-4 w-4 shrink-0 text-[#94681C]" />
          <div>
            <strong className="text-[#231F1B]">Verified Knowledge Demo Mode:</strong> {setupNotice}
          </div>
        </div>
      )}

      <div className="mt-6 grid gap-6 lg:grid-cols-12">
        {/* Left Sidebar: Sessions + Suggested Prompts */}
        <aside className="space-y-5 lg:col-span-4 xl:col-span-3">
          <button
            type="button"
            onClick={startNewChat}
            className="flex w-full items-center justify-center gap-2 rounded-2xl bg-[#A64B2A] px-4 py-3 text-sm font-semibold text-white shadow-xs transition hover:bg-[#8A3B1E]"
          >
            <PlusCircle className="h-4 w-4" />
            New Heritage Conversation
          </button>

          {user && sessions.length > 0 && (
            <div className="rounded-2xl border border-[#E6DCCB] bg-white p-4">
              <h2 className="text-xs font-bold uppercase tracking-wider text-[#7B5E47]">
                Recent Conversations
              </h2>
              <div className="mt-2.5 max-h-56 space-y-1.5 overflow-y-auto">
                {sessions.map((s) => (
                  <button
                    key={s.id}
                    type="button"
                    onClick={() => loadSession(s.id)}
                    className={`w-full rounded-xl px-3 py-2 text-left text-xs transition ${
                      sessionId === s.id
                        ? 'bg-[#F5EBD6] font-semibold text-[#94681C]'
                        : 'text-[#5E544A] hover:bg-[#FAF6EE]'
                    }`}
                  >
                    <p className="truncate">{s.title}</p>
                    <p className="text-[10px] opacity-75">{s.language}</p>
                  </button>
                ))}
              </div>
            </div>
          )}

          <div className="rounded-2xl border border-[#E6DCCB] bg-white p-4">
            <h2 className="flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider text-[#7B5E47]">
              <Sparkles className="h-3.5 w-3.5 text-[#B8862D]" />
              Suggested Questions
            </h2>
            <div className="mt-3 space-y-2">
              {suggestions.map((q, idx) => (
                <button
                  key={idx}
                  type="button"
                  onClick={() => sendMessage(q)}
                  className="w-full rounded-xl border border-[#EFE6D5] bg-[#FAF6EE] px-3 py-2 text-left text-xs leading-relaxed text-[#3B342D] transition hover:border-[#B8862D] hover:bg-[#F5EBD6]/50"
                >
                  {q}
                </button>
              ))}
            </div>
          </div>
        </aside>

        {/* Main Chat Area */}
        <section className="flex h-[680px] flex-col overflow-hidden rounded-3xl border border-[#E6DCCB] bg-white shadow-sm lg:col-span-8 xl:col-span-9">
          <div className="flex-1 space-y-5 overflow-y-auto p-5 sm:p-6">
            {messages.length === 0 ? (
              <div className="flex h-full flex-col items-center justify-center text-center px-4">
                <span className="flex h-14 w-14 items-center justify-center rounded-2xl bg-[#F5EBD6] text-[#94681C]">
                  <Sparkles className="h-7 w-7" />
                </span>
                <h2 className="mt-4 font-serif-display text-3xl font-bold text-[#231F1B]">
                  Ask Anything About Indian Heritage
                </h2>
                <p className="mt-2 max-w-lg text-sm text-[#5E544A]">
                  Ask about builders, dynasties, architectural symbolism, 2-hour walking tours,
                  nearby monuments, or switch language to Hindi or Kannada. Answers are grounded
                  using RAG retrieval from verified heritage records.
                </p>
              </div>
            ) : (
              messages.map((msg) => (
                <div
                  key={msg.id}
                  className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}
                >
                  <div
                    className={`max-w-[88%] rounded-2xl px-4 py-3.5 text-sm leading-relaxed sm:max-w-[78%] ${
                      msg.role === 'user'
                        ? 'bg-[#A64B2A] text-white'
                        : 'border border-[#E6DCCB] bg-[#FAF6EE] text-[#231F1B]'
                    }`}
                  >
                    <FormattedMessage content={msg.content} isUser={msg.role === 'user'} />

                    {msg.role === 'assistant' && (
                      <div className="mt-3 flex flex-wrap items-center justify-between gap-2 border-t border-[#E6DCCB] pt-2.5">
                        <span className="text-[11px] font-medium text-[#7B5E47]">
                          Source Mode:{' '}
                          {msg.mode === 'gemini'
                            ? 'Gemini + RAG Grounded'
                            : 'Verified Knowledge Demo'}
                        </span>
                        {ttsSupported && (
                          <button
                            type="button"
                            onClick={() => speak(msg.content, language)}
                            className="inline-flex items-center gap-1 rounded-lg bg-white px-2.5 py-1 text-[11px] font-semibold text-[#94681C] border border-[#E6DCCB] hover:border-[#B8862D]"
                          >
                            <Volume2 className="h-3 w-3" />
                            Listen
                          </button>
                        )}
                      </div>
                    )}

                    {msg.role === 'assistant' && msg.references && msg.references.length > 0 && (
                      <div className="mt-2.5 rounded-xl bg-white/80 p-2.5 text-xs">
                        <p className="flex items-center gap-1 font-semibold text-[#7B5E47]">
                          <BookMarked className="h-3.5 w-3.5 text-[#B8862D]" />
                          Verified References
                        </p>
                        <ul className="mt-1 space-y-1">
                          {msg.references.map((ref, rIdx) => (
                            <li key={rIdx} className="flex items-center justify-between gap-2 text-[#5E544A]">
                              <span className="truncate">{ref.title || ref.source_name}</span>
                              {(ref.source_url || ref.url) && (
                                <a
                                  href={ref.source_url || ref.url}
                                  target="_blank"
                                  rel="noreferrer"
                                  className="inline-flex shrink-0 items-center gap-0.5 font-semibold text-[#A64B2A] hover:underline"
                                >
                                  Source <ExternalLink className="h-3 w-3" />
                                </a>
                              )}
                            </li>
                          ))}
                        </ul>
                      </div>
                    )}
                  </div>
                </div>
              ))
            )}

            {sending && (
              <div className="flex justify-start">
                <div className="inline-flex items-center gap-2 rounded-2xl border border-[#E6DCCB] bg-[#FAF6EE] px-4 py-3 text-sm text-[#5E544A]">
                  <Loader2 className="h-4 w-4 animate-spin text-[#B8862D]" />
                  Consulting heritage archives...
                </div>
              </div>
            )}
            <div ref={chatEndRef} />
          </div>

          {error && (
            <div className="border-t border-red-200 bg-red-50 px-4 py-2 text-xs text-red-700">
              {error}
            </div>
          )}

          {/* Input Bar */}
          <form
            onSubmit={(e) => {
              e.preventDefault();
              sendMessage();
            }}
            className="flex items-center gap-2 border-t border-[#E6DCCB] bg-[#FAF6EE] p-3.5"
          >
            {sttSupported && (
              <button
                type="button"
                onClick={() => startListening(language)}
                title="Ask by voice"
                className={`inline-flex h-10 w-10 shrink-0 items-center justify-center rounded-xl border transition ${
                  listening
                    ? 'border-[#A64B2A] bg-[#A64B2A] text-white animate-pulse'
                    : 'border-[#DCD0BC] bg-white text-[#5E544A] hover:text-[#A64B2A]'
                }`}
              >
                <Mic className="h-4 w-4" />
              </button>
            )}
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder={`Ask your Heritage Guide in ${language}...`}
              className="flex-1 rounded-xl border border-[#DCD0BC] bg-white px-4 py-2.5 text-sm text-[#231F1B] focus:border-[#B8862D] focus:outline-none"
            />
            <button
              type="submit"
              disabled={sending || !input.trim()}
              className="inline-flex items-center gap-1.5 rounded-xl bg-[#B8862D] px-5 py-2.5 text-sm font-semibold text-white transition hover:bg-[#94681C] disabled:opacity-50"
            >
              <Send className="h-4 w-4" />
              Send
            </button>
          </form>
        </section>
      </div>
    </div>
  );
};
