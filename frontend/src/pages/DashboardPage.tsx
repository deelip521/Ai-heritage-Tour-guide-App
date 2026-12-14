import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  Award,
  Clock,
  Heart,
  Languages,
  Route,
  Save,
  User as UserIcon,
} from 'lucide-react';
import { api } from '../services/api';
import { useAuth } from '../context/AuthContext';
import type { DashboardData, DestinationSummary } from '../types';
import { DestinationCard } from '../components/DestinationCard';

export const DashboardPage: React.FC = () => {
  const { user, refreshUser } = useAuth();
  const [data, setData] = useState<DashboardData | null>(null);
  const [loading, setLoading] = useState(true);

  // Profile editor state
  const [name, setName] = useState(user?.name || '');
  const [language, setLanguage] = useState(user?.preferred_language || 'English');
  const [bio, setBio] = useState(user?.bio || '');
  const [savedMsg, setSavedMsg] = useState('');

  const loadDashboard = async () => {
    setLoading(true);
    try {
      const res = await api.getDashboard();
      setData(res);
      setName(res.user.name);
      setLanguage(res.user.preferred_language);
      setBio(res.user.bio || '');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadDashboard();
  }, []);

  const handleToggleFav = async (dest: DestinationSummary) => {
    if (dest.is_favourite) {
      await api.removeFavourite(dest.id);
    } else {
      await api.addFavourite(dest.id);
    }
    loadDashboard();
  };

  const handleSaveProfile = async (e: React.FormEvent) => {
    e.preventDefault();
    await api.updateProfile({ name, preferred_language: language, bio });
    await refreshUser();
    setSavedMsg('Preferences updated');
    setTimeout(() => setSavedMsg(''), 2500);
  };

  if (loading || !data) {
    return (
      <div className="mx-auto max-w-7xl px-4 py-12">
        <div className="h-64 animate-pulse rounded-3xl bg-[#EFE8DA]" />
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-7xl px-4 py-10 sm:px-6 lg:px-8">
      {/* Welcome Banner */}
      <div className="rounded-3xl border border-[#E6DCCB] bg-[#F8F3E8] p-6 sm:p-8">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <p className="text-xs font-bold uppercase tracking-widest text-[#B8862D]">
              Personal Heritage Dashboard
            </p>
            <h1 className="mt-1 font-serif-display text-3xl font-bold text-[#231F1B] sm:text-4xl">
              Namaste, {data.user.name}
            </h1>
            <p className="mt-1 text-sm text-[#5E544A]">
              Preferred Language: <strong>{data.user.preferred_language}</strong>
            </p>
          </div>
          <div className="flex gap-3">
            <Link
              to="/ai-guide"
              className="rounded-xl bg-[#A64B2A] px-4 py-2.5 text-xs font-semibold text-white"
            >
              Ask AI Guide
            </Link>
            <Link
              to="/trip-planner"
              className="rounded-xl bg-[#B8862D] px-4 py-2.5 text-xs font-semibold text-white"
            >
              Plan a Trip
            </Link>
          </div>
        </div>

        {/* Summary Metrics */}
        <div className="mt-6 grid grid-cols-2 gap-4 sm:grid-cols-4">
          {[
            { icon: Heart, label: 'Saved Favourites', val: data.favourites.length },
            { icon: Clock, label: 'Recently Explored', val: data.recently_explored.length },
            { icon: Route, label: 'Saved Itineraries', val: data.saved_itineraries.length },
            { icon: Award, label: 'Quizzes Taken', val: data.quiz_scores.length },
          ].map(({ icon: Icon, label, val }) => (
            <div key={label} className="rounded-2xl border border-[#E6DCCB] bg-white p-4">
              <Icon className="h-4 w-4 text-[#B8862D]" />
              <p className="mt-2 font-serif-display text-2xl font-bold text-[#231F1B]">{val}</p>
              <p className="text-xs text-[#5E544A]">{label}</p>
            </div>
          ))}
        </div>
      </div>

      {/* Favourite Destinations */}
      <section className="mt-10">
        <h2 className="font-serif-display text-2xl font-bold text-[#231F1B]">
          Favourite Destinations
        </h2>
        {data.favourites.length === 0 ? (
          <p className="mt-3 text-sm text-[#5E544A]">
            No favourites saved yet.{' '}
            <Link to="/explore" className="font-semibold text-[#A64B2A] hover:underline">
              Explore monuments
            </Link>{' '}
            and tap the heart icon to save them here.
          </p>
        ) : (
          <div className="mt-4 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
            {data.favourites.map((d) => (
              <DestinationCard key={d.id} destination={d} onToggleFavourite={handleToggleFav} />
            ))}
          </div>
        )}
      </section>

      {/* Recently Explored */}
      {data.recently_explored.length > 0 && (
        <section className="mt-10">
          <h2 className="font-serif-display text-2xl font-bold text-[#231F1B]">
            Recently Explored Places
          </h2>
          <div className="mt-4 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
            {data.recently_explored.map((d) => (
              <Link
                key={d.id}
                to={`/destinations/${d.slug}`}
                className="rounded-2xl border border-[#E6DCCB] bg-white p-4 transition hover:border-[#B8862D]"
              >
                <p className="text-xs font-semibold text-[#B8862D]">{d.state}</p>
                <p className="mt-1 font-serif-display text-lg font-bold text-[#231F1B]">{d.name}</p>
                <p className="mt-1 text-xs text-[#5E544A] line-clamp-2">{d.short_description}</p>
              </Link>
            ))}
          </div>
        </section>
      )}

      {/* Itineraries, Quiz Scores & Profile Preferences */}
      <div className="mt-10 grid gap-8 lg:grid-cols-3">
        {/* Saved Itineraries */}
        <section className="rounded-2xl border border-[#E6DCCB] bg-white p-6">
          <h3 className="flex items-center gap-2 font-serif-display text-xl font-bold text-[#231F1B]">
            <Route className="h-5 w-5 text-[#B8862D]" />
            Saved Itineraries
          </h3>
          {data.saved_itineraries.length === 0 ? (
            <p className="mt-3 text-xs text-[#5E544A]">No saved trips yet.</p>
          ) : (
            <div className="mt-4 space-y-3">
              {data.saved_itineraries.map((it) => (
                <div key={it.id} className="rounded-xl bg-[#FAF6EE] p-3 text-xs">
                  <p className="font-semibold text-[#231F1B]">{it.title}</p>
                  <p className="mt-0.5 text-[#7B5E47]">
                    {it.num_days} Days • {it.budget} • {it.stops.length} stops
                  </p>
                </div>
              ))}
            </div>
          )}
        </section>

        {/* Quiz Scores */}
        <section className="rounded-2xl border border-[#E6DCCB] bg-white p-6">
          <h3 className="flex items-center gap-2 font-serif-display text-xl font-bold text-[#231F1B]">
            <Award className="h-5 w-5 text-[#B8862D]" />
            Quiz Scores
          </h3>
          {data.quiz_scores.length === 0 ? (
            <p className="mt-3 text-xs text-[#5E544A]">
              Take a{' '}
              <Link to="/quiz" className="font-semibold text-[#A64B2A] hover:underline">
                heritage quiz
              </Link>{' '}
              to track your score here.
            </p>
          ) : (
            <div className="mt-4 space-y-3">
              {data.quiz_scores.map((q) => (
                <div
                  key={q.id}
                  className="flex items-center justify-between rounded-xl bg-[#FAF6EE] p-3 text-xs"
                >
                  <div>
                    <p className="font-semibold text-[#231F1B]">{q.quiz_title}</p>
                    <p className="text-[#7B5E47]">
                      {q.score} / {q.total_questions} correct
                    </p>
                  </div>
                  <span className="rounded-full bg-[#B8862D] px-2.5 py-1 font-bold text-white">
                    {q.percentage}%
                  </span>
                </div>
              ))}
            </div>
          )}
        </section>

        {/* Profile & Language Preferences */}
        <form
          onSubmit={handleSaveProfile}
          className="space-y-4 rounded-2xl border border-[#E6DCCB] bg-white p-6"
        >
          <h3 className="flex items-center gap-2 font-serif-display text-xl font-bold text-[#231F1B]">
            <UserIcon className="h-5 w-5 text-[#B8862D]" />
            Profile &amp; Preferences
          </h3>
          <div>
            <label className="block text-xs font-bold uppercase text-[#7B5E47]">Name</label>
            <input
              type="text"
              value={name}
              onChange={(e) => setName(e.target.value)}
              className="mt-1 w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
            />
          </div>
          <div>
            <label className="flex items-center gap-1 text-xs font-bold uppercase text-[#7B5E47]">
              <Languages className="h-3.5 w-3.5" /> Preferred Language
            </label>
            <select
              value={language}
              onChange={(e) => setLanguage(e.target.value)}
              className="mt-1 w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
            >
              {['English', 'Hindi', 'Kannada', 'Tamil', 'Telugu', 'Marathi', 'Bengali'].map(
                (l) => (
                  <option key={l} value={l}>
                    {l}
                  </option>
                )
              )}
            </select>
          </div>
          <div>
            <label className="block text-xs font-bold uppercase text-[#7B5E47]">Bio</label>
            <textarea
              rows={2}
              value={bio}
              onChange={(e) => setBio(e.target.value)}
              className="mt-1 w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
            />
          </div>
          <button
            type="submit"
            className="inline-flex items-center gap-1.5 rounded-xl bg-[#A64B2A] px-4 py-2 text-xs font-semibold text-white"
          >
            <Save className="h-3.5 w-3.5" />
            Save Preferences
          </button>
          {savedMsg && <span className="ml-2 text-xs text-emerald-700">{savedMsg}</span>}
        </form>
      </div>
    </div>
  );
};
