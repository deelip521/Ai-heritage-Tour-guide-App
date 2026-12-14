import React, { useEffect, useState } from 'react';
import {
  Award,
  CheckCircle2,
  Loader2,
  RefreshCw,
  Sparkles,
  XCircle,
} from 'lucide-react';
import { api } from '../services/api';
import type {
  DestinationSummary,
  QuizDetail,
  QuizSubmitResponse,
  QuizSummary,
} from '../types';

export const QuizPage: React.FC = () => {
  const [quizzes, setQuizzes] = useState<QuizSummary[]>([]);
  const [destinations, setDestinations] = useState<DestinationSummary[]>([]);
  const [difficultyFilter, setDifficultyFilter] = useState('all');

  const [activeQuiz, setActiveQuiz] = useState<QuizDetail | null>(null);
  const [answers, setAnswers] = useState<Record<number, number>>({});
  const [result, setResult] = useState<QuizSubmitResponse | null>(null);
  const [submitting, setSubmitting] = useState(false);

  // AI Generator state
  const [genTopic, setGenTopic] = useState('Karnataka Heritage & Architecture');
  const [genDestId, setGenDestId] = useState<number | null>(null);
  const [genDiff, setGenDiff] = useState('medium');
  const [generating, setGenerating] = useState(false);

  const loadQuizzes = () => {
    api.listQuizzes(difficultyFilter).then(setQuizzes).catch(() => {});
  };

  useEffect(() => {
    loadQuizzes();
  }, [difficultyFilter]);

  useEffect(() => {
    api.listDestinations({ page_size: 25, sort: 'name' }).then((r) => setDestinations(r.items)).catch(() => {});
  }, []);

  const startQuiz = async (id: number) => {
    const q = await api.getQuiz(id);
    setActiveQuiz(q);
    setAnswers({});
    setResult(null);
  };

  const handleSubmit = async () => {
    if (!activeQuiz) return;
    setSubmitting(true);
    try {
      const res = await api.submitQuiz(activeQuiz.id, answers);
      setResult(res);
    } finally {
      setSubmitting(false);
    }
  };

  const handleGenerateAIQuiz = async (e: React.FormEvent) => {
    e.preventDefault();
    setGenerating(true);
    try {
      const generated = await api.generateQuiz({
        destination_id: genDestId,
        topic: genTopic,
        difficulty: genDiff,
        num_questions: 5,
      });
      setActiveQuiz(generated);
      setAnswers({});
      setResult(null);
      loadQuizzes();
    } finally {
      setGenerating(false);
    }
  };

  if (activeQuiz && result) {
    return (
      <div className="mx-auto max-w-4xl px-4 py-10 sm:px-6">
        <div className="rounded-3xl border border-[#E6DCCB] bg-white p-8 shadow-sm text-center">
          <span className="inline-flex h-14 w-14 items-center justify-center rounded-2xl bg-[#F5EBD6] text-[#94681C]">
            <Award className="h-8 w-8" />
          </span>
          <h1 className="mt-4 font-serif-display text-4xl font-bold text-[#231F1B]">
            {result.quiz_title}
          </h1>
          <p className="mt-2 text-lg font-semibold text-[#A64B2A]">
            Score: {result.score} / {result.total_questions} ({result.percentage}%)
          </p>

          <div className="mt-6 flex justify-center gap-3">
            <button
              type="button"
              onClick={() => startQuiz(activeQuiz.id)}
              className="inline-flex items-center gap-2 rounded-xl bg-[#B8862D] px-5 py-2.5 text-sm font-semibold text-white"
            >
              <RefreshCw className="h-4 w-4" /> Retake Quiz
            </button>
            <button
              type="button"
              onClick={() => {
                setActiveQuiz(null);
                setResult(null);
              }}
              className="rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-5 py-2.5 text-sm font-semibold text-[#231F1B]"
            >
              Back to All Quizzes
            </button>
          </div>
        </div>

        <div className="mt-8 space-y-4">
          {result.feedback.map((fb, idx) => (
            <div
              key={fb.question_id}
              className={`rounded-2xl border p-5 ${
                fb.is_correct
                  ? 'border-emerald-200 bg-emerald-50/50'
                  : 'border-amber-200 bg-amber-50/50'
              }`}
            >
              <div className="flex items-start gap-3">
                {fb.is_correct ? (
                  <CheckCircle2 className="mt-0.5 h-5 w-5 shrink-0 text-emerald-600" />
                ) : (
                  <XCircle className="mt-0.5 h-5 w-5 shrink-0 text-[#A64B2A]" />
                )}
                <div>
                  <p className="font-semibold text-[#231F1B]">
                    {idx + 1}. {fb.question_text}
                  </p>
                  <p className="mt-1.5 text-sm text-[#3B342D]">{fb.explanation}</p>
                  <p className="mt-1.5 text-xs font-medium text-[#7B5E47]">
                    Source: {fb.source_reference}
                  </p>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    );
  }

  if (activeQuiz) {
    const answeredCount = Object.keys(answers).length;
    const progressPct = Math.round((answeredCount / activeQuiz.questions.length) * 100);

    return (
      <div className="mx-auto max-w-4xl px-4 py-10 sm:px-6">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div>
            <span className="text-xs font-bold uppercase tracking-wider text-[#B8862D]">
              {activeQuiz.category} • {activeQuiz.difficulty}
            </span>
            <h1 className="font-serif-display text-3xl font-bold text-[#231F1B]">
              {activeQuiz.title}
            </h1>
          </div>
          <button
            type="button"
            onClick={() => setActiveQuiz(null)}
            className="text-xs font-semibold text-[#A64B2A] hover:underline"
          >
            Exit Quiz
          </button>
        </div>

        {/* Progress */}
        <div className="mt-5">
          <div className="flex justify-between text-xs text-[#5E544A]">
            <span>
              Answered {answeredCount} of {activeQuiz.questions.length}
            </span>
            <span>{progressPct}%</span>
          </div>
          <div className="mt-1.5 h-2 w-full overflow-hidden rounded-full bg-[#E6DCCB]">
            <div
              className="h-full bg-[#B8862D] transition-all"
              style={{ width: `${progressPct}%` }}
            />
          </div>
        </div>

        <div className="mt-6 space-y-6">
          {activeQuiz.questions.map((q, qIdx) => (
            <div key={q.id} className="rounded-2xl border border-[#E6DCCB] bg-white p-6 shadow-xs">
              <p className="font-semibold text-[#231F1B]">
                {qIdx + 1}. {q.question_text}
              </p>
              <div className="mt-4 grid gap-2.5 sm:grid-cols-2">
                {q.options.map((opt, optIdx) => {
                  const selected = answers[q.id] === optIdx;
                  return (
                    <button
                      key={optIdx}
                      type="button"
                      onClick={() => setAnswers((prev) => ({ ...prev, [q.id]: optIdx }))}
                      className={`rounded-xl border px-4 py-3 text-left text-sm transition ${
                        selected
                          ? 'border-[#A64B2A] bg-[#A64B2A] font-semibold text-white'
                          : 'border-[#E6DCCB] bg-[#FAF6EE] text-[#231F1B] hover:border-[#B8862D]'
                      }`}
                    >
                      {opt}
                    </button>
                  );
                })}
              </div>
            </div>
          ))}
        </div>

        <div className="mt-8 flex justify-end">
          <button
            type="button"
            disabled={submitting || answeredCount === 0}
            onClick={handleSubmit}
            className="rounded-xl bg-[#A64B2A] px-8 py-3 text-sm font-semibold text-white shadow-sm hover:bg-[#8A3B1E] disabled:opacity-50"
          >
            {submitting ? 'Scoring...' : 'Submit Answers'}
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-7xl px-4 py-10 sm:px-6 lg:px-8">
      <div className="flex flex-wrap items-end justify-between gap-4 border-b border-[#E6DCCB] pb-6">
        <div>
          <p className="text-xs font-bold uppercase tracking-widest text-[#B8862D]">
            Interactive Learning
          </p>
          <h1 className="mt-1 font-serif-display text-4xl font-bold text-[#231F1B]">
            Indian Heritage Quizzes
          </h1>
        </div>
        <div className="flex gap-2">
          {['all', 'easy', 'medium', 'hard'].map((d) => (
            <button
              key={d}
              type="button"
              onClick={() => setDifficultyFilter(d)}
              className={`rounded-full px-3.5 py-1.5 text-xs font-semibold capitalize ${
                difficultyFilter === d
                  ? 'bg-[#A64B2A] text-white'
                  : 'border border-[#E6DCCB] bg-white text-[#5E544A]'
              }`}
            >
              {d}
            </button>
          ))}
        </div>
      </div>

      <div className="mt-8 grid gap-8 lg:grid-cols-12">
        {/* Quiz Cards */}
        <div className="grid gap-5 sm:grid-cols-2 lg:col-span-8">
          {quizzes.map((q) => (
            <div
              key={q.id}
              className="flex flex-col rounded-2xl border border-[#E6DCCB] bg-white p-6 shadow-xs"
            >
              <div className="flex items-center justify-between text-xs font-bold uppercase tracking-wider">
                <span className="text-[#B8862D]">{q.category}</span>
                <span className="rounded-full bg-[#FAF6EE] px-2.5 py-0.5 text-[#7B5E47]">
                  {q.difficulty}
                </span>
              </div>
              <h2 className="mt-2 font-serif-display text-2xl font-bold text-[#231F1B]">
                {q.title}
              </h2>
              <p className="mt-2 flex-1 text-sm text-[#5E544A]">{q.description}</p>
              <div className="mt-4 flex items-center justify-between border-t border-[#F0E8D8] pt-4">
                <span className="text-xs font-medium text-[#7B5E47]">
                  {q.question_count} Questions {q.is_ai_generated ? '• AI Generated' : ''}
                </span>
                <button
                  type="button"
                  onClick={() => startQuiz(q.id)}
                  className="rounded-xl bg-[#B8862D] px-4 py-2 text-xs font-semibold text-white hover:bg-[#94681C]"
                >
                  Start Quiz
                </button>
              </div>
            </div>
          ))}
        </div>

        {/* Generate AI Quiz */}
        <form
          onSubmit={handleGenerateAIQuiz}
          className="h-fit space-y-4 rounded-3xl border border-[#E6DCCB] bg-[#F8F3E8] p-6 lg:col-span-4"
        >
          <div className="flex items-center gap-2">
            <Sparkles className="h-5 w-5 text-[#A64B2A]" />
            <h2 className="font-serif-display text-2xl font-bold text-[#231F1B]">
              Generate Custom Quiz
            </h2>
          </div>
          <p className="text-xs text-[#5E544A]">
            Create a fresh 5-question quiz grounded in verified Heritage Guide knowledge.
          </p>

          <div>
            <label className="block text-xs font-bold uppercase text-[#7B5E47]">
              Focus Monument (Optional)
            </label>
            <select
              value={genDestId ?? ''}
              onChange={(e) => setGenDestId(e.target.value ? Number(e.target.value) : null)}
              className="mt-1 w-full rounded-xl border border-[#DCD0BC] bg-white px-3 py-2 text-xs"
            >
              <option value="">Pan-Indian Heritage Topic</option>
              {destinations.map((d) => (
                <option key={d.id} value={d.id}>
                  {d.name}
                </option>
              ))}
            </select>
          </div>

          <div>
            <label className="block text-xs font-bold uppercase text-[#7B5E47]">Topic</label>
            <input
              type="text"
              value={genTopic}
              onChange={(e) => setGenTopic(e.target.value)}
              className="mt-1 w-full rounded-xl border border-[#DCD0BC] bg-white px-3 py-2 text-xs"
            />
          </div>

          <div>
            <label className="block text-xs font-bold uppercase text-[#7B5E47]">Difficulty</label>
            <select
              value={genDiff}
              onChange={(e) => setGenDiff(e.target.value)}
              className="mt-1 w-full rounded-xl border border-[#DCD0BC] bg-white px-3 py-2 text-xs"
            >
              <option value="easy">Easy</option>
              <option value="medium">Medium</option>
              <option value="hard">Hard</option>
            </select>
          </div>

          <button
            type="submit"
            disabled={generating}
            className="flex w-full items-center justify-center gap-2 rounded-xl bg-[#A64B2A] py-2.5 text-xs font-semibold text-white hover:bg-[#8A3B1E]"
          >
            {generating ? (
              <>
                <Loader2 className="h-4 w-4 animate-spin" /> Generating...
              </>
            ) : (
              'Create & Play Quiz'
            )}
          </button>
        </form>
      </div>
    </div>
  );
};
