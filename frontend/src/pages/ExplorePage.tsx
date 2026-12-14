import React, { useCallback, useEffect, useState } from 'react';
import { useNavigate, useSearchParams } from 'react-router-dom';
import { Filter, Search, SlidersHorizontal } from 'lucide-react';
import { api } from '../services/api';
import { useAuth } from '../context/AuthContext';
import type { DestinationSummary } from '../types';
import { DestinationCard } from '../components/DestinationCard';

const HERITAGE_CATEGORIES = [
  'All',
  'Historical Monuments',
  'Ancient Temples',
  'Forts and Palaces',
  'Archaeological Sites',
  'UNESCO World Heritage Sites',
  'Museums',
  'Cultural Heritage Locations',
  'Natural Heritage Locations',
];

export const ExplorePage: React.FC = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  const [search, setSearch] = useState(searchParams.get('search') || '');
  const [category, setCategory] = useState(searchParams.get('category') || 'All');
  const [stateFilter, setStateFilter] = useState(searchParams.get('state') || 'all');
  const [sort, setSort] = useState('popularity');
  const [page, setPage] = useState(1);

  const [destinations, setDestinations] = useState<DestinationSummary[]>([]);
  const [states, setStates] = useState<string[]>([]);
  const [total, setTotal] = useState(0);
  const [totalPages, setTotalPages] = useState(1);
  const [loading, setLoading] = useState(true);

  const { user } = useAuth();
  const navigate = useNavigate();

  const fetchDestinations = useCallback(async () => {
    setLoading(true);
    try {
      const res = await api.listDestinations({
        search: search.trim() || undefined,
        category: category === 'All' ? undefined : category,
        state: stateFilter === 'all' ? undefined : stateFilter,
        sort,
        page,
        page_size: 9,
      });
      setDestinations(res.items);
      setTotal(res.total);
      setTotalPages(res.total_pages);
      setStates(res.states);
    } catch {
      setDestinations([]);
    } finally {
      setLoading(false);
    }
  }, [search, category, stateFilter, sort, page]);

  useEffect(() => {
    fetchDestinations();
  }, [fetchDestinations]);

  const handleSearchSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setPage(1);
    const next = new URLSearchParams(searchParams);
    if (search.trim()) next.set('search', search.trim());
    else next.delete('search');
    setSearchParams(next);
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
      setDestinations((prev) =>
        prev.map((d) => (d.id === dest.id ? { ...d, is_favourite: !d.is_favourite } : d))
      );
    } catch {
      // ignore
    }
  };

  return (
    <div className="mx-auto max-w-7xl px-4 py-10 sm:px-6 lg:px-8">
      <div className="border-b border-[#E6DCCB] pb-8">
        <p className="text-xs font-bold uppercase tracking-widest text-[#B8862D]">
          Destination Discovery
        </p>
        <h1 className="mt-1 font-serif-display text-4xl font-bold text-[#231F1B] sm:text-5xl">
          Explore India&apos;s Heritage
        </h1>
        <p className="mt-2 max-w-2xl text-sm text-[#5E544A]">
          Search across verified monuments, temples, forts, stepwells, museums, and natural
          heritage sites. Filter by category or state to plan your next cultural journey.
        </p>

        {/* Search & Controls */}
        <div className="mt-6 grid gap-3 lg:grid-cols-12">
          <form
            onSubmit={handleSearchSubmit}
            className="flex items-center gap-2 rounded-2xl border border-[#DCD0BC] bg-white px-3.5 py-2 shadow-xs lg:col-span-6"
          >
            <Search className="h-4 w-4 text-[#7B5E47]" />
            <input
              type="text"
              value={search}
              onChange={(e) => {
                setSearch(e.target.value);
                setPage(1);
              }}
              placeholder="Search Hampi, Taj Mahal, Karnataka, Chalukya..."
              className="w-full bg-transparent text-sm text-[#231F1B] focus:outline-none"
            />
          </form>

          <div className="flex items-center gap-2 rounded-2xl border border-[#DCD0BC] bg-white px-3.5 py-2 lg:col-span-3">
            <Filter className="h-4 w-4 shrink-0 text-[#7B5E47]" />
            <select
              aria-label="Filter by state"
              value={stateFilter}
              onChange={(e) => {
                setStateFilter(e.target.value);
                setPage(1);
              }}
              className="w-full bg-transparent text-sm text-[#231F1B] focus:outline-none"
            >
              <option value="all">All States</option>
              {states.map((st) => (
                <option key={st} value={st}>
                  {st}
                </option>
              ))}
            </select>
          </div>

          <div className="flex items-center gap-2 rounded-2xl border border-[#DCD0BC] bg-white px-3.5 py-2 lg:col-span-3">
            <SlidersHorizontal className="h-4 w-4 shrink-0 text-[#7B5E47]" />
            <select
              aria-label="Sort destinations"
              value={sort}
              onChange={(e) => {
                setSort(e.target.value);
                setPage(1);
              }}
              className="w-full bg-transparent text-sm text-[#231F1B] focus:outline-none"
            >
              <option value="popularity">Sort: Popularity</option>
              <option value="name">Sort: Name (A–Z)</option>
              <option value="duration">Sort: Visit Duration</option>
              <option value="newest">Sort: Recently Added</option>
            </select>
          </div>
        </div>

        {/* Category Pills */}
        <div className="mt-5 flex flex-wrap gap-2">
          {HERITAGE_CATEGORIES.map((cat) => {
            const active = category === cat;
            return (
              <button
                key={cat}
                type="button"
                onClick={() => {
                  setCategory(cat);
                  setPage(1);
                }}
                className={`rounded-full px-3.5 py-1.5 text-xs font-semibold transition ${
                  active
                    ? 'bg-[#A64B2A] text-white shadow-xs'
                    : 'border border-[#E6DCCB] bg-white text-[#5E544A] hover:border-[#B8862D] hover:text-[#231F1B]'
                }`}
              >
                {cat}
              </button>
            );
          })}
        </div>
      </div>

      {/* Results Header */}
      <div className="mt-6 flex items-center justify-between text-sm text-[#5E544A]">
        <span>
          Showing <strong className="text-[#231F1B]">{destinations.length}</strong> of{' '}
          <strong className="text-[#231F1B]">{total}</strong> heritage destinations
        </span>
        {(search || category !== 'All' || stateFilter !== 'all') && (
          <button
            type="button"
            onClick={() => {
              setSearch('');
              setCategory('All');
              setStateFilter('all');
              setPage(1);
              setSearchParams({});
            }}
            className="text-xs font-semibold text-[#A64B2A] hover:underline"
          >
            Reset Filters
          </button>
        )}
      </div>

      {/* Grid */}
      {loading ? (
        <div className="mt-6 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
          {[1, 2, 3, 4, 5, 6].map((n) => (
            <div key={n} className="h-80 animate-pulse rounded-2xl bg-[#EFE8DA]" />
          ))}
        </div>
      ) : destinations.length === 0 ? (
        <div className="mt-12 rounded-2xl border border-[#E6DCCB] bg-white p-12 text-center">
          <h3 className="font-serif-display text-2xl font-bold text-[#231F1B]">
            No matching destinations found
          </h3>
          <p className="mt-2 text-sm text-[#5E544A]">
            Try clearing one of your category or state filters, or search for another monument.
          </p>
        </div>
      ) : (
        <div className="mt-6 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
          {destinations.map((dest) => (
            <DestinationCard
              key={dest.id}
              destination={dest}
              onToggleFavourite={handleToggleFavourite}
            />
          ))}
        </div>
      )}

      {/* Pagination */}
      {totalPages > 1 && (
        <div className="mt-10 flex items-center justify-center gap-2">
          <button
            type="button"
            disabled={page <= 1}
            onClick={() => setPage((p) => Math.max(1, p - 1))}
            className="rounded-xl border border-[#DCD0BC] bg-white px-4 py-2 text-sm font-medium text-[#231F1B] disabled:opacity-40"
          >
            Previous
          </button>
          <span className="px-3 text-sm text-[#5E544A]">
            Page <strong className="text-[#231F1B]">{page}</strong> of {totalPages}
          </span>
          <button
            type="button"
            disabled={page >= totalPages}
            onClick={() => setPage((p) => Math.min(totalPages, p + 1))}
            className="rounded-xl border border-[#DCD0BC] bg-white px-4 py-2 text-sm font-medium text-[#231F1B] disabled:opacity-40"
          >
            Next
          </button>
        </div>
      )}
    </div>
  );
};
