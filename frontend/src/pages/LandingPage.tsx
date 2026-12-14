import React, { useEffect, useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import {
  ArrowRight,
  BookOpen,
  Compass,
  MapPin,
  MessageSquareText,
  Route,
  Search,
  Sparkles,
  Volume2,
} from 'lucide-react';
import { api } from '../services/api';
import { useAuth } from '../context/AuthContext';
import type { CulturalArticle, DestinationSummary } from '../types';
import { DestinationCard } from '../components/DestinationCard';
import { HeritageImage } from '../components/HeritageImage';

export const LandingPage: React.FC = () => {
  const [searchQuery, setSearchQuery] = useState('');
  const [featured, setFeatured] = useState<DestinationSummary[]>([]);
  const [popular, setPopular] = useState<DestinationSummary[]>([]);
  const [articles, setArticles] = useState<CulturalArticle[]>([]);
  const [loading, setLoading] = useState(true);
  const { user } = useAuth();
  const navigate = useNavigate();

  useEffect(() => {
    let active = true;
    async function loadHome() {
      try {
        const [featRes, popRes, cultRes] = await Promise.all([
          api.listDestinations({ featured: true, page_size: 3 }),
          api.listDestinations({ sort: 'popularity', page_size: 6 }),
          api.listCulture(),
        ]);
        if (!active) return;
        setFeatured(featRes.items);
        setPopular(popRes.items);
        setArticles(cultRes.items.slice(0, 3));
      } catch {
        // handled cleanly
      } finally {
        if (active) setLoading(false);
      }
    }
    loadHome();
    return () => {
      active = false;
    };
  }, [user]);

  const handleSearchSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    navigate(`/explore${searchQuery.trim() ? `?search=${encodeURIComponent(searchQuery.trim())}` : ''}`);
  };

  const handleToggleFavourite = async (dest: DestinationSummary) => {
    if (!user) {
      navigate('/login');
      return;
    }
    try {
      if (dest.is_favourite) {
        await api.removeFavourite(dest.id);
      } else {
        await api.addFavourite(dest.id);
      }
      const updater = (list: DestinationSummary[]) =>
        list.map((item) =>
          item.id === dest.id ? { ...item, is_favourite: !dest.is_favourite } : item
        );
      setFeatured(updater);
      setPopular(updater);
    } catch {
      // ignore transient error
    }
  };

  return (
    <div>
      {/* Hero Section */}
      <section className="relative overflow-hidden border-b border-[#E6DCCB] bg-[#231F1B] text-[#FAF6EE]">
        <div className="absolute inset-0">
          <HeritageImage
            src="/images/hampi.jpg"
            alt="Hampi Stone Chariot Indian Heritage"
            className="h-full w-full object-cover opacity-45"
          />
          <div className="absolute inset-0 bg-gradient-to-r from-[#1D1814]/95 via-[#1D1814]/80 to-[#1D1814]/55" />
        </div>

        <div className="relative mx-auto max-w-7xl px-4 py-20 sm:px-6 sm:py-28 lg:px-8">
          <motion.div
            initial={{ opacity: 0, y: 16 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
            className="max-w-3xl"
          >
            <span className="inline-flex items-center gap-2 rounded-full border border-[#B8862D]/50 bg-[#B8862D]/20 px-3.5 py-1 text-xs font-semibold tracking-wide text-[#F5D28B]">
              <Sparkles className="h-3.5 w-3.5" />
              AI-Powered Heritage Tourism Companion
            </span>
            <h1 className="mt-5 font-serif-display text-4xl font-bold leading-tight text-white sm:text-6xl">
              Discover India&apos;s Timeless Heritage.
            </h1>
            <p className="mt-4 max-w-2xl text-base leading-relaxed text-[#E6DCCB] sm:text-lg">
              Explore centuries-old monuments, temples, and living cultural traditions with an
              intelligent historian guide—offering grounded historical insights, multilingual
              explanations, audio narration, and personalized travel itineraries.
            </p>

            {/* Hero Search */}
            <form
              onSubmit={handleSearchSubmit}
              className="mt-8 flex flex-col gap-2.5 rounded-2xl border border-white/15 bg-white/95 p-2 shadow-xl sm:flex-row sm:items-center"
            >
              <div className="flex flex-1 items-center gap-2.5 px-3">
                <Search className="h-5 w-5 shrink-0 text-[#7B5E47]" />
                <input
                  type="text"
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  placeholder="Search monuments, forts, temples and historical places..."
                  className="w-full bg-transparent py-2 text-sm text-[#231F1B] placeholder-[#7B5E47]/70 focus:outline-none"
                />
              </div>
              <button
                type="submit"
                className="rounded-xl bg-[#A64B2A] px-6 py-3 text-sm font-semibold text-white transition hover:bg-[#8A3B1E]"
              >
                Search Places
              </button>
            </form>

            {/* CTA Buttons */}
            <div className="mt-6 flex flex-wrap gap-3.5">
              <Link
                to="/explore"
                className="inline-flex items-center gap-2 rounded-xl bg-[#B8862D] px-5 py-3 text-sm font-semibold text-white shadow-sm transition hover:bg-[#94681C]"
              >
                <Compass className="h-4 w-4" />
                Explore Heritage
              </Link>
              <Link
                to="/ai-guide"
                className="inline-flex items-center gap-2 rounded-xl border border-[#F5D28B]/50 bg-white/10 px-5 py-3 text-sm font-semibold text-white backdrop-blur-xs transition hover:bg-white/20"
              >
                <MessageSquareText className="h-4 w-4 text-[#F5D28B]" />
                Ask AI Guide
              </Link>
            </div>
          </motion.div>
        </div>
      </section>

      {/* Featured Destinations */}
      <section className="mx-auto max-w-7xl px-4 py-16 sm:px-6 lg:px-8">
        <div className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <p className="text-xs font-bold uppercase tracking-widest text-[#B8862D]">
              Curated Landmarks
            </p>
            <h2 className="mt-1 font-serif-display text-3xl font-bold text-[#231F1B] sm:text-4xl">
              Featured Destinations
            </h2>
          </div>
          <Link
            to="/explore"
            className="inline-flex items-center gap-1.5 text-sm font-semibold text-[#A64B2A] hover:underline"
          >
            View all 22+ sites <ArrowRight className="h-4 w-4" />
          </Link>
        </div>

        {loading ? (
          <div className="mt-8 grid gap-6 md:grid-cols-3">
            {[1, 2, 3].map((i) => (
              <div key={i} className="h-80 animate-pulse rounded-2xl bg-[#EFE8DA]" />
            ))}
          </div>
        ) : (
          <div className="mt-8 grid gap-6 md:grid-cols-3">
            {featured.map((dest) => (
              <DestinationCard
                key={dest.id}
                destination={dest}
                onToggleFavourite={handleToggleFavourite}
              />
            ))}
          </div>
        )}
      </section>

      {/* How Heritage Guide Works */}
      <section className="border-y border-[#E6DCCB] bg-[#F3ECE0] py-16">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="text-center max-w-2xl mx-auto">
            <p className="text-xs font-bold uppercase tracking-widest text-[#B8862D]">
              Intelligent Travel Companion
            </p>
            <h2 className="mt-1 font-serif-display text-3xl font-bold text-[#231F1B] sm:text-4xl">
              How Heritage Guide Works
            </h2>
          </div>

          <div className="mt-10 grid gap-6 md:grid-cols-4">
            {[
              {
                icon: Search,
                title: '1. Discover & Locate',
                desc: 'Browse verified monuments across Indian states, filter by dynasty or era, and locate nearby sites on interactive OpenStreetMap views.',
              },
              {
                icon: MessageSquareText,
                title: '2. Ask the AI Historian',
                desc: 'Converse with our RAG-grounded Gemini guide in English, Hindi, Kannada, or regional languages with verifiable citations.',
              },
              {
                icon: Volume2,
                title: '3. Listen On-Site',
                desc: 'Turn historical introductions and AI explanations into clear audio narration with adjustable playback speeds.',
              },
              {
                icon: Route,
                title: '4. Plan & Test Knowledge',
                desc: 'Generate personalized day-wise itineraries around your pace and budget, then test yourself with heritage quizzes.',
              },
            ].map(({ icon: Icon, title, desc }) => (
              <div
                key={title}
                className="rounded-2xl border border-[#E6DCCB] bg-white p-6 shadow-xs"
              >
                <span className="inline-flex h-11 w-11 items-center justify-center rounded-xl bg-[#F5EBD6] text-[#94681C]">
                  <Icon className="h-5 w-5" />
                </span>
                <h3 className="mt-4 font-serif-display text-xl font-bold text-[#231F1B]">
                  {title}
                </h3>
                <p className="mt-2 text-sm leading-relaxed text-[#5E544A]">{desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Popular Heritage Locations */}
      <section className="mx-auto max-w-7xl px-4 py-16 sm:px-6 lg:px-8">
        <div className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <p className="text-xs font-bold uppercase tracking-widest text-[#B8862D]">
              Most Visited Monuments
            </p>
            <h2 className="mt-1 font-serif-display text-3xl font-bold text-[#231F1B] sm:text-4xl">
              Popular Heritage Locations
            </h2>
          </div>
          <Link
            to="/map"
            className="inline-flex items-center gap-1.5 text-sm font-semibold text-[#A64B2A] hover:underline"
          >
            <MapPin className="h-4 w-4" /> Open Heritage Map
          </Link>
        </div>

        <div className="mt-8 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
          {popular.map((dest) => (
            <DestinationCard
              key={dest.id}
              destination={dest}
              onToggleFavourite={handleToggleFavourite}
            />
          ))}
        </div>
      </section>

      {/* Cultural Discovery Section */}
      <section className="border-t border-[#E6DCCB] bg-[#F8F3E8] py-16">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="flex flex-wrap items-end justify-between gap-4">
            <div>
              <p className="text-xs font-bold uppercase tracking-widest text-[#B8862D]">
                Traditions, Craft &amp; Stories
              </p>
              <h2 className="mt-1 font-serif-display text-3xl font-bold text-[#231F1B] sm:text-4xl">
                Cultural Discovery
              </h2>
            </div>
            <Link
              to="/culture"
              className="inline-flex items-center gap-1.5 text-sm font-semibold text-[#A64B2A] hover:underline"
            >
              <BookOpen className="h-4 w-4" /> Explore All Articles
            </Link>
          </div>

          <div className="mt-8 grid gap-6 md:grid-cols-3">
            {articles.map((art) => (
              <Link
                key={art.id}
                to={`/culture/${art.slug}`}
                className="group overflow-hidden rounded-2xl border border-[#E6DCCB] bg-white shadow-xs transition hover:-translate-y-0.5 hover:shadow-md"
              >
                <div className="h-44 overflow-hidden bg-[#EFE6D5]">
                  <HeritageImage
                    src={art.image_url}
                    alt={art.title}
                    className="h-full w-full object-cover transition duration-500 group-hover:scale-105"
                  />
                </div>
                <div className="p-5">
                  <div className="flex items-center justify-between text-xs font-semibold text-[#B8862D]">
                    <span>{art.category}</span>
                    <span className="text-[#7B5E47]">{art.region}</span>
                  </div>
                  <h3 className="mt-1.5 font-serif-display text-xl font-bold text-[#231F1B] group-hover:text-[#A64B2A]">
                    {art.title}
                  </h3>
                  <p className="mt-2 line-clamp-2 text-sm text-[#5E544A]">{art.summary}</p>
                </div>
              </Link>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
};
