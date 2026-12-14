import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  AlertCircle,
  BookmarkCheck,
  Calendar,
  Clock,
  Loader2,
  MapPin,
  Route,
  Sparkles,
  Trash2,
  Users,
  Wallet,
} from 'lucide-react';
import { api } from '../services/api';
import { useAuth } from '../context/AuthContext';
import type { DestinationSummary, Itinerary } from '../types';

const INTEREST_OPTIONS = [
  'History',
  'Architecture',
  'Photography',
  'Temples',
  'Culture',
  'Museums',
  'Local food',
];

export const TripPlannerPage: React.FC = () => {
  const { user } = useAuth();
  const [destinations, setDestinations] = useState<DestinationSummary[]>([]);
  const [destinationInput, setDestinationInput] = useState('Hampi');
  const [travelDate, setTravelDate] = useState('');
  const [numDays, setNumDays] = useState(2);
  const [availableHours, setAvailableHours] = useState(7);
  const [budget, setBudget] = useState('Moderate');
  const [numTravellers, setNumTravellers] = useState(2);
  const [interests, setInterests] = useState<string[]>(['History', 'Architecture', 'Temples']);
  const [travelPace, setTravelPace] = useState('Balanced');

  const [generating, setGenerating] = useState(false);
  const [error, setError] = useState('');
  const [activeItinerary, setActiveItinerary] = useState<Itinerary | null>(null);
  const [savedList, setSavedList] = useState<Itinerary[]>([]);

  useEffect(() => {
    api.listDestinations({ page_size: 30, sort: 'name' }).then((res) => setDestinations(res.items)).catch(() => {});
    if (user) {
      api.listItineraries().then(setSavedList).catch(() => {});
    }
  }, [user]);

  const toggleInterest = (item: string) => {
    setInterests((prev) =>
      prev.includes(item) ? prev.filter((x) => x !== item) : [...prev, item]
    );
  };

  const handleGenerate = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!destinationInput.trim()) return;
    setGenerating(true);
    setError('');

    const matched = destinations.find(
      (d) => d.name.toLowerCase() === destinationInput.trim().toLowerCase()
    );

    try {
      const result = await api.generateItinerary({
        destination: destinationInput.trim(),
        destination_id: matched?.id ?? null,
        travel_date: travelDate || undefined,
        num_days: numDays,
        available_hours: availableHours,
        budget,
        num_travellers: numTravellers,
        interests: interests.length ? interests : ['History'],
        travel_pace: travelPace,
        save_itinerary: Boolean(user),
      });
      setActiveItinerary(result);
      if (user) {
        api.listItineraries().then(setSavedList).catch(() => {});
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to generate itinerary.');
    } finally {
      setGenerating(false);
    }
  };

  const handleDeleteSaved = async (id: number) => {
    try {
      await api.deleteItinerary(id);
      setSavedList((prev) => prev.filter((it) => it.id !== id));
      if (activeItinerary?.id === id) setActiveItinerary(null);
    } catch {
      // ignore
    }
  };

  const dayNumbers = activeItinerary
    ? Array.from(new Set(activeItinerary.stops.map((s) => s.day_number))).sort((a, b) => a - b)
    : [];

  return (
    <div className="mx-auto max-w-7xl px-4 py-10 sm:px-6 lg:px-8">
      <div className="border-b border-[#E6DCCB] pb-6">
        <p className="text-xs font-bold uppercase tracking-widest text-[#B8862D]">
          Personalized Itinerary Builder
        </p>
        <h1 className="mt-1 font-serif-display text-4xl font-bold text-[#231F1B]">
          AI Heritage Trip Planner
        </h1>
        <p className="mt-2 max-w-2xl text-sm text-[#5E544A]">
          Design a realistic day-by-day cultural route tailored to your destination, available
          hours, budget, and heritage interests.
        </p>
      </div>

      <div className="mt-8 grid gap-8 lg:grid-cols-12">
        {/* Form */}
        <form
          onSubmit={handleGenerate}
          className="space-y-5 rounded-3xl border border-[#E6DCCB] bg-white p-6 shadow-sm lg:col-span-5"
        >
          <div>
            <label className="block text-xs font-bold uppercase tracking-wider text-[#7B5E47]">
              Destination or Region
            </label>
            <input
              type="text"
              list="heritage-dest-list"
              value={destinationInput}
              onChange={(e) => setDestinationInput(e.target.value)}
              required
              placeholder="e.g., Hampi, Mysuru, Jaipur, Agra"
              className="mt-1.5 w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3.5 py-2.5 text-sm focus:border-[#B8862D] focus:outline-none"
            />
            <datalist id="heritage-dest-list">
              {destinations.map((d) => (
                <option key={d.id} value={d.name} />
              ))}
            </datalist>
          </div>

          <div className="grid grid-cols-2 gap-3">
            <div>
              <label className="block text-xs font-bold uppercase tracking-wider text-[#7B5E47]">
                Travel Date
              </label>
              <input
                type="date"
                value={travelDate}
                onChange={(e) => setTravelDate(e.target.value)}
                className="mt-1.5 w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-sm focus:border-[#B8862D] focus:outline-none"
              />
            </div>
            <div>
              <label className="block text-xs font-bold uppercase tracking-wider text-[#7B5E47]">
                Days (1–14)
              </label>
              <input
                type="number"
                min={1}
                max={14}
                value={numDays}
                onChange={(e) => setNumDays(Number(e.target.value))}
                className="mt-1.5 w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-sm focus:border-[#B8862D] focus:outline-none"
              />
            </div>
          </div>

          <div className="grid grid-cols-3 gap-3">
            <div>
              <label className="block text-xs font-bold uppercase tracking-wider text-[#7B5E47]">
                Hours / Day
              </label>
              <input
                type="number"
                min={2}
                max={14}
                step={0.5}
                value={availableHours}
                onChange={(e) => setAvailableHours(Number(e.target.value))}
                className="mt-1.5 w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-sm"
              />
            </div>
            <div>
              <label className="block text-xs font-bold uppercase tracking-wider text-[#7B5E47]">
                Travellers
              </label>
              <input
                type="number"
                min={1}
                max={30}
                value={numTravellers}
                onChange={(e) => setNumTravellers(Number(e.target.value))}
                className="mt-1.5 w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-sm"
              />
            </div>
            <div>
              <label className="block text-xs font-bold uppercase tracking-wider text-[#7B5E47]">
                Budget Tier
              </label>
              <select
                value={budget}
                onChange={(e) => setBudget(e.target.value)}
                className="mt-1.5 w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-2.5 py-2 text-sm"
              >
                <option value="Budget">Budget</option>
                <option value="Moderate">Moderate</option>
                <option value="Comfort">Comfort</option>
                <option value="Luxury">Luxury</option>
              </select>
            </div>
          </div>

          <div>
            <label className="block text-xs font-bold uppercase tracking-wider text-[#7B5E47]">
              Preferred Travel Pace
            </label>
            <div className="mt-1.5 grid grid-cols-3 gap-2">
              {['Relaxed', 'Balanced', 'Fast-paced'].map((pace) => (
                <button
                  key={pace}
                  type="button"
                  onClick={() => setTravelPace(pace)}
                  className={`rounded-xl py-2 text-xs font-semibold transition ${
                    travelPace === pace
                      ? 'bg-[#B8862D] text-white'
                      : 'border border-[#DCD0BC] bg-[#FAF6EE] text-[#5E544A]'
                  }`}
                >
                  {pace}
                </button>
              ))}
            </div>
          </div>

          <div>
            <label className="block text-xs font-bold uppercase tracking-wider text-[#7B5E47]">
              Interests
            </label>
            <div className="mt-2 flex flex-wrap gap-2">
              {INTEREST_OPTIONS.map((item) => {
                const active = interests.includes(item);
                return (
                  <button
                    key={item}
                    type="button"
                    onClick={() => toggleInterest(item)}
                    className={`rounded-full px-3 py-1.5 text-xs font-semibold transition ${
                      active
                        ? 'bg-[#A64B2A] text-white'
                        : 'border border-[#DCD0BC] bg-[#FAF6EE] text-[#5E544A]'
                    }`}
                  >
                    {item}
                  </button>
                );
              })}
            </div>
          </div>

          {error && <p className="text-xs font-medium text-red-600">{error}</p>}

          <button
            type="submit"
            disabled={generating}
            className="flex w-full items-center justify-center gap-2 rounded-xl bg-[#A64B2A] py-3 text-sm font-semibold text-white shadow-sm transition hover:bg-[#8A3B1E] disabled:opacity-50"
          >
            {generating ? (
              <>
                <Loader2 className="h-4 w-4 animate-spin" />
                Crafting Itinerary...
              </>
            ) : (
              <>
                <Sparkles className="h-4 w-4" />
                Generate Personalized Itinerary
              </>
            )}
          </button>

          {!user && (
            <p className="text-center text-xs text-[#7B5E47]">
              <Link to="/login" className="font-semibold text-[#A64B2A] hover:underline">
                Sign in
              </Link>{' '}
              to automatically save generated itineraries to your dashboard.
            </p>
          )}
        </form>

        {/* Output Panel */}
        <div className="space-y-6 lg:col-span-7">
          {activeItinerary ? (
            <div className="rounded-3xl border border-[#E6DCCB] bg-white p-6 shadow-sm">
              {activeItinerary.setup_notice && (
                <div className="mb-4 flex items-start gap-2.5 rounded-xl border border-[#B8862D]/40 bg-[#F5EBD6]/70 p-3 text-xs text-[#5E544A]">
                  <AlertCircle className="mt-0.5 h-4 w-4 shrink-0 text-[#94681C]" />
                  <span>{activeItinerary.setup_notice}</span>
                </div>
              )}

              <div className="flex flex-wrap items-start justify-between gap-3 border-b border-[#F0E8D8] pb-4">
                <div>
                  <span className="text-[11px] font-bold uppercase tracking-wider text-[#B8862D]">
                    {activeItinerary.mode === 'gemini' ? 'Gemini AI Itinerary' : 'Verified Knowledge Itinerary'}
                  </span>
                  <h2 className="mt-1 font-serif-display text-3xl font-bold text-[#231F1B]">
                    {activeItinerary.title}
                  </h2>
                </div>
                {activeItinerary.id && (
                  <span className="inline-flex items-center gap-1 rounded-full bg-emerald-50 px-3 py-1 text-xs font-semibold text-emerald-700 border border-emerald-200">
                    <BookmarkCheck className="h-3.5 w-3.5" />
                    Saved to Account
                  </span>
                )}
              </div>

              <p className="mt-3 text-sm leading-relaxed text-[#3B342D]">
                {activeItinerary.overview}
              </p>

              <div className="mt-4 flex flex-wrap gap-3 text-xs text-[#5E544A]">
                <span className="inline-flex items-center gap-1 rounded-lg bg-[#FAF6EE] px-2.5 py-1">
                  <Calendar className="h-3.5 w-3.5 text-[#B8862D]" />
                  {activeItinerary.num_days} Day(s)
                </span>
                <span className="inline-flex items-center gap-1 rounded-lg bg-[#FAF6EE] px-2.5 py-1">
                  <Users className="h-3.5 w-3.5 text-[#B8862D]" />
                  {activeItinerary.num_travellers} Traveller(s)
                </span>
                <span className="inline-flex items-center gap-1 rounded-lg bg-[#FAF6EE] px-2.5 py-1">
                  <Wallet className="h-3.5 w-3.5 text-[#B8862D]" />
                  {activeItinerary.budget}
                </span>
              </div>

              {/* Day-by-Day Stops */}
              <div className="mt-6 space-y-6">
                {dayNumbers.map((day) => (
                  <div key={day} className="rounded-2xl border border-[#EFE6D5] bg-[#FAF6EE] p-4">
                    <h3 className="font-serif-display text-xl font-bold text-[#A64B2A]">
                      Day {day}
                    </h3>
                    <div className="mt-3 space-y-3">
                      {activeItinerary.stops
                        .filter((s) => s.day_number === day)
                        .map((stop, idx) => (
                          <div
                            key={idx}
                            className="rounded-xl border border-[#E6DCCB] bg-white p-4"
                          >
                            <div className="flex flex-wrap items-center justify-between gap-2">
                              <span className="text-xs font-bold uppercase tracking-wider text-[#B8862D]">
                                {stop.time_slot}
                              </span>
                              <div className="flex items-center gap-3 text-xs text-[#7B5E47]">
                                <span className="inline-flex items-center gap-1">
                                  <Clock className="h-3 w-3" /> {stop.duration_hours}h
                                </span>
                                {stop.travel_distance_km != null && stop.travel_distance_km > 0 && (
                                  <span className="inline-flex items-center gap-1">
                                    <MapPin className="h-3 w-3" /> {stop.travel_distance_km} km
                                  </span>
                                )}
                              </div>
                            </div>
                            <h4 className="mt-1 font-semibold text-[#231F1B]">{stop.title}</h4>
                            <p className="mt-1 text-xs leading-relaxed text-[#5E544A]">
                              {stop.description}
                            </p>
                            {stop.tips && (
                              <p className="mt-2 rounded-lg bg-[#F8F3E8] px-2.5 py-1.5 text-[11px] text-[#7B5E47]">
                                <strong>Tip:</strong> {stop.tips}
                              </p>
                            )}
                          </div>
                        ))}
                    </div>
                  </div>
                ))}
              </div>

              {/* Budget & Tips */}
              <div className="mt-6 grid gap-4 sm:grid-cols-2">
                <div className="rounded-2xl border border-[#E6DCCB] bg-[#F8F3E8] p-4">
                  <h4 className="text-xs font-bold uppercase tracking-wider text-[#7B5E47]">
                    Estimated Budget Guide
                  </h4>
                  <p className="mt-2 text-xs leading-relaxed text-[#3B342D]">
                    {activeItinerary.estimated_budget_breakdown}
                  </p>
                </div>
                <div className="rounded-2xl border border-[#E6DCCB] bg-[#F8F3E8] p-4">
                  <h4 className="text-xs font-bold uppercase tracking-wider text-[#7B5E47]">
                    Practical Travel Tips
                  </h4>
                  <ul className="mt-2 list-disc space-y-1 pl-4 text-xs text-[#3B342D]">
                    {activeItinerary.practical_tips.map((tip, i) => (
                      <li key={i}>{tip}</li>
                    ))}
                  </ul>
                </div>
              </div>
            </div>
          ) : (
            <div className="flex h-80 flex-col items-center justify-center rounded-3xl border border-dashed border-[#DCD0BC] bg-white p-8 text-center">
              <Route className="h-10 w-10 text-[#B8862D]" />
              <h3 className="mt-3 font-serif-display text-2xl font-bold text-[#231F1B]">
                Your Custom Heritage Route Appears Here
              </h3>
              <p className="mt-2 max-w-md text-sm text-[#5E544A]">
                Select your destination, days, budget, and cultural interests on the left to
                build a structured itinerary.
              </p>
            </div>
          )}

          {user && savedList.length > 0 && (
            <div className="rounded-2xl border border-[#E6DCCB] bg-white p-5">
              <h3 className="font-serif-display text-xl font-bold text-[#231F1B]">
                Your Saved Itineraries
              </h3>
              <div className="mt-3 space-y-2">
                {savedList.map((it) => (
                  <div
                    key={it.id}
                    className="flex items-center justify-between rounded-xl border border-[#EFE6D5] bg-[#FAF6EE] px-4 py-2.5"
                  >
                    <button
                      type="button"
                      onClick={() => setActiveItinerary(it)}
                      className="text-left"
                    >
                      <p className="text-sm font-semibold text-[#231F1B] hover:text-[#A64B2A]">
                        {it.title}
                      </p>
                      <p className="text-xs text-[#7B5E47]">
                        {it.num_days} days • {it.budget} • {it.travel_pace}
                      </p>
                    </button>
                    {it.id && (
                      <button
                        type="button"
                        onClick={() => handleDeleteSaved(it.id!)}
                        aria-label="Delete itinerary"
                        className="rounded-lg p-1.5 text-[#7B5E47] hover:bg-white hover:text-[#A64B2A]"
                      >
                        <Trash2 className="h-4 w-4" />
                      </button>
                    )}
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
