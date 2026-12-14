import React, { useEffect, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import { ArrowLeft, BookOpen, ExternalLink, MapPin, Search } from 'lucide-react';
import { api } from '../services/api';
import type { CulturalArticle } from '../types';
import { HeritageImage } from '../components/HeritageImage';
import { AudioNarrator } from '../components/AudioNarrator';

export const CulturePage: React.FC = () => {
  const { slug } = useParams<{ slug?: string }>();
  const [articles, setArticles] = useState<CulturalArticle[]>([]);
  const [categories, setCategories] = useState<string[]>([]);
  const [selectedCat, setSelectedCat] = useState('All');
  const [search, setSearch] = useState('');
  const [activeArticle, setActiveArticle] = useState<CulturalArticle | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (slug) {
      setLoading(true);
      api
        .getCultureArticle(slug)
        .then(setActiveArticle)
        .catch(() => setActiveArticle(null))
        .finally(() => setLoading(false));
    } else {
      setActiveArticle(null);
      setLoading(true);
      api
        .listCulture({
          category: selectedCat === 'All' ? undefined : selectedCat,
          search: search.trim() || undefined,
        })
        .then((res) => {
          setArticles(res.items);
          setCategories(res.categories);
        })
        .finally(() => setLoading(false));
    }
  }, [slug, selectedCat, search]);

  if (slug) {
    if (loading) {
      return (
        <div className="mx-auto max-w-4xl px-4 py-12">
          <div className="h-80 animate-pulse rounded-3xl bg-[#EFE8DA]" />
        </div>
      );
    }
    if (!activeArticle) {
      return (
        <div className="mx-auto max-w-4xl px-4 py-16 text-center">
          <h2 className="font-serif-display text-3xl font-bold">Article not found</h2>
          <Link to="/culture" className="mt-4 inline-block text-sm font-semibold text-[#A64B2A]">
            ← Back to Cultural Discovery
          </Link>
        </div>
      );
    }

    return (
      <div className="mx-auto max-w-4xl px-4 py-10 sm:px-6">
        <Link
          to="/culture"
          className="inline-flex items-center gap-1.5 text-sm font-medium text-[#7B5E47] hover:text-[#A64B2A]"
        >
          <ArrowLeft className="h-4 w-4" /> All Cultural Articles
        </Link>

        <article className="mt-5 overflow-hidden rounded-3xl border border-[#E6DCCB] bg-white shadow-sm">
          <div className="h-72 w-full sm:h-96">
            <HeritageImage
              src={activeArticle.image_url}
              alt={activeArticle.title}
              className="h-full w-full object-cover"
            />
          </div>
          <div className="p-6 sm:p-10">
            <div className="flex flex-wrap items-center gap-3 text-xs font-bold uppercase tracking-wider text-[#B8862D]">
              <span>{activeArticle.category}</span>
              <span>•</span>
              <span className="text-[#7B5E47]">{activeArticle.region}</span>
            </div>
            <h1 className="mt-2 font-serif-display text-3xl font-bold text-[#231F1B] sm:text-5xl">
              {activeArticle.title}
            </h1>
            <p className="mt-3 text-base font-medium text-[#5E544A]">{activeArticle.summary}</p>

            <div className="mt-6">
              <AudioNarrator
                text={`${activeArticle.title}. ${activeArticle.summary}. ${activeArticle.content}`}
                title="Listen to Cultural Story"
              />
            </div>

            <div className="mt-6 space-y-4 whitespace-pre-line text-sm leading-7 text-[#3B342D]">
              {activeArticle.content}
            </div>

            {activeArticle.related_destinations && activeArticle.related_destinations.length > 0 && (
              <div className="mt-8 border-t border-[#E6DCCB] pt-6">
                <h3 className="font-serif-display text-2xl font-bold text-[#231F1B]">
                  Related Heritage Destinations
                </h3>
                <div className="mt-4 grid gap-4 sm:grid-cols-2">
                  {activeArticle.related_destinations.map((d) => (
                    <Link
                      key={d.id}
                      to={`/destinations/${d.slug}`}
                      className="flex items-center gap-3 rounded-2xl border border-[#E6DCCB] bg-[#FAF6EE] p-3 hover:border-[#B8862D]"
                    >
                      <HeritageImage
                        src={d.image_url}
                        alt={d.name}
                        className="h-14 w-14 shrink-0 rounded-xl object-cover"
                      />
                      <div>
                        <p className="text-sm font-semibold text-[#231F1B]">{d.name}</p>
                        <p className="flex items-center gap-1 text-xs text-[#7B5E47]">
                          <MapPin className="h-3 w-3 text-[#A64B2A]" />
                          {d.city}, {d.state}
                        </p>
                      </div>
                    </Link>
                  ))}
                </div>
              </div>
            )}

            {activeArticle.sources && activeArticle.sources.length > 0 && (
              <div className="mt-6 rounded-2xl bg-[#F8F3E8] p-4 text-xs">
                <p className="font-bold text-[#231F1B]">Sources &amp; Further Reading</p>
                <ul className="mt-2 space-y-1 text-[#5E544A]">
                  {activeArticle.sources.map((s, idx) => (
                    <li key={idx} className="flex items-center justify-between">
                      <span>
                        {s.title} {s.publisher ? `— ${s.publisher}` : ''}
                      </span>
                      {s.url && (
                        <a
                          href={s.url}
                          target="_blank"
                          rel="noreferrer"
                          className="inline-flex items-center gap-1 font-semibold text-[#A64B2A] hover:underline"
                        >
                          View <ExternalLink className="h-3 w-3" />
                        </a>
                      )}
                    </li>
                  ))}
                </ul>
              </div>
            )}
          </div>
        </article>
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-7xl px-4 py-10 sm:px-6 lg:px-8">
      <div className="border-b border-[#E6DCCB] pb-8">
        <p className="text-xs font-bold uppercase tracking-widest text-[#B8862D]">
          Traditions, Festivals &amp; Architecture
        </p>
        <h1 className="mt-1 font-serif-display text-4xl font-bold text-[#231F1B] sm:text-5xl">
          Cultural Discovery
        </h1>
        <p className="mt-2 max-w-2xl text-sm text-[#5E544A]">
          Explore India&apos;s living artistic traditions, regional crafts, temple design styles,
          festivals, and historical personalities—linked directly to the sites where they live on.
        </p>

        <div className="mt-6 flex flex-wrap items-center justify-between gap-4">
          <div className="flex flex-wrap gap-2">
            {['All', ...categories].map((cat) => (
              <button
                key={cat}
                type="button"
                onClick={() => setSelectedCat(cat)}
                className={`rounded-full px-3.5 py-1.5 text-xs font-semibold transition ${
                  selectedCat === cat
                    ? 'bg-[#A64B2A] text-white'
                    : 'border border-[#E6DCCB] bg-white text-[#5E544A] hover:border-[#B8862D]'
                }`}
              >
                {cat}
              </button>
            ))}
          </div>

          <div className="flex items-center gap-2 rounded-xl border border-[#DCD0BC] bg-white px-3 py-2">
            <Search className="h-4 w-4 text-[#7B5E47]" />
            <input
              type="text"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder="Search traditions, art..."
              className="w-48 bg-transparent text-xs focus:outline-none"
            />
          </div>
        </div>
      </div>

      {loading ? (
        <div className="mt-8 grid gap-6 md:grid-cols-3">
          {[1, 2, 3].map((i) => (
            <div key={i} className="h-72 animate-pulse rounded-2xl bg-[#EFE8DA]" />
          ))}
        </div>
      ) : (
        <div className="mt-8 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
          {articles.map((art) => (
            <Link
              key={art.id}
              to={`/culture/${art.slug}`}
              className="group flex flex-col overflow-hidden rounded-2xl border border-[#E6DCCB] bg-white shadow-xs transition hover:-translate-y-0.5 hover:shadow-md"
            >
              <div className="h-48 overflow-hidden bg-[#EFE6D5]">
                <HeritageImage
                  src={art.image_url}
                  alt={art.title}
                  className="h-full w-full object-cover transition duration-500 group-hover:scale-105"
                />
              </div>
              <div className="flex flex-1 flex-col p-5">
                <div className="flex items-center justify-between text-xs font-semibold text-[#B8862D]">
                  <span>{art.category}</span>
                  <span className="text-[#7B5E47]">{art.region}</span>
                </div>
                <h2 className="mt-1.5 font-serif-display text-2xl font-bold text-[#231F1B] group-hover:text-[#A64B2A]">
                  {art.title}
                </h2>
                <p className="mt-2 flex-1 text-sm leading-relaxed text-[#5E544A]">{art.summary}</p>
                <span className="mt-4 inline-flex items-center gap-1.5 text-xs font-semibold text-[#A64B2A]">
                  <BookOpen className="h-3.5 w-3.5" /> Read Full Story
                </span>
              </div>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
};
