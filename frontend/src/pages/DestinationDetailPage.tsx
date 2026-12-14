import React, { useEffect, useRef, useState } from 'react';
import { Link, useNavigate, useParams } from 'react-router-dom';
import L from 'leaflet';
import {
  ArrowLeft,
  BookOpen,
  Calendar,
  Clock,
  Compass,
  ExternalLink,
  Heart,
  Info,
  Landmark,
  MapPin,
  MessageSquareText,
  Share2,
  Sparkles,
  Volume2,
} from 'lucide-react';
import { api } from '../services/api';
import { useAuth } from '../context/AuthContext';
import type { DestinationDetail } from '../types';
import { HeritageImage } from '../components/HeritageImage';
import { AudioNarrator } from '../components/AudioNarrator';

export const DestinationDetailPage: React.FC = () => {
  const { slug } = useParams<{ slug: string }>();
  const [dest, setDest] = useState<DestinationDetail | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [showAudio, setShowAudio] = useState(false);
  const [shareMsg, setShareMsg] = useState('');
  const mapContainerRef = useRef<HTMLDivElement | null>(null);
  const mapInstanceRef = useRef<L.Map | null>(null);

  const { user } = useAuth();
  const navigate = useNavigate();

  useEffect(() => {
    if (!slug) return;
    setLoading(true);
    api
      .getDestination(slug)
      .then((data) => {
        setDest(data);
        setError('');
      })
      .catch((err) => setError(err.message || 'Destination not found.'))
      .finally(() => setLoading(false));
  }, [slug]);

  useEffect(() => {
    if (!dest || !mapContainerRef.current) return;
    if (mapInstanceRef.current) {
      mapInstanceRef.current.remove();
      mapInstanceRef.current = null;
    }

    const map = L.map(mapContainerRef.current).setView([dest.latitude, dest.longitude], 13);
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
      attribution: '&copy; OpenStreetMap contributors',
    }).addTo(map);

    const marker = L.circleMarker([dest.latitude, dest.longitude], {
      radius: 10,
      fillColor: '#A64B2A',
      color: '#FFFFFF',
      weight: 3,
      fillOpacity: 0.95,
    }).addTo(map);
    marker.bindPopup(`<strong>${dest.name}</strong><br/>${dest.city}, ${dest.state}`).openPopup();

    mapInstanceRef.current = map;
    return () => {
      map.remove();
      mapInstanceRef.current = null;
    };
  }, [dest]);

  const handleFavourite = async () => {
    if (!dest) return;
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
      setDest({ ...dest, is_favourite: !dest.is_favourite });
    } catch {
      // ignore
    }
  };

  const handleShare = async () => {
    if (!dest) return;
    const url = window.location.href;
    if (navigator.share) {
      try {
        await navigator.share({ title: dest.name, text: dest.short_description, url });
        return;
      } catch {
        // fallback to clipboard
      }
    }
    await navigator.clipboard.writeText(url);
    setShareMsg('Link copied to clipboard');
    setTimeout(() => setShareMsg(''), 2500);
  };

  if (loading) {
    return (
      <div className="mx-auto max-w-6xl px-4 py-12">
        <div className="h-96 animate-pulse rounded-3xl bg-[#EFE8DA]" />
      </div>
    );
  }

  if (error || !dest) {
    return (
      <div className="mx-auto max-w-4xl px-4 py-16 text-center">
        <h2 className="font-serif-display text-3xl font-bold">{error || 'Monument not found'}</h2>
        <Link to="/explore" className="mt-4 inline-block text-sm font-semibold text-[#A64B2A]">
          ← Back to Explore Heritage
        </Link>
      </div>
    );
  }

  const narrationScript = `${dest.name} in ${dest.city}, ${dest.state}. Historical period: ${dest.historical_period}. ${dest.detailed_history} Architecture: ${dest.architecture} Cultural Significance: ${dest.cultural_significance}`;

  return (
    <div className="mx-auto max-w-6xl px-4 py-8 sm:px-6 lg:px-8">
      <Link
        to="/explore"
        className="inline-flex items-center gap-1.5 text-sm font-medium text-[#7B5E47] hover:text-[#A64B2A]"
      >
        <ArrowLeft className="h-4 w-4" />
        Back to Explore Heritage
      </Link>

      {/* Hero Card */}
      <div className="mt-4 overflow-hidden rounded-3xl border border-[#E6DCCB] bg-white shadow-sm">
        <div className="relative h-72 w-full sm:h-[420px]">
          <HeritageImage
            src={dest.image_url}
            alt={dest.name}
            className="h-full w-full object-cover"
          />
          <div className="absolute inset-0 bg-gradient-to-t from-black/75 via-black/25 to-transparent" />
          <div className="absolute bottom-6 left-6 right-6 text-white">
            <div className="flex flex-wrap items-center gap-2">
              <span className="rounded-full bg-[#B8862D] px-3 py-1 text-xs font-semibold text-white">
                {dest.category}
              </span>
              {dest.unesco_status && (
                <span className="rounded-full bg-white/20 px-3 py-1 text-xs font-semibold backdrop-blur-xs">
                  {dest.unesco_status}
                </span>
              )}
            </div>
            <h1 className="mt-2 font-serif-display text-3xl font-bold sm:text-5xl">
              {dest.name}
            </h1>
            <div className="mt-2 flex flex-wrap items-center gap-4 text-sm text-white/90">
              <span className="inline-flex items-center gap-1.5">
                <MapPin className="h-4 w-4 text-[#F5D28B]" />
                {dest.city}, {dest.state}, {dest.country}
              </span>
              <span className="inline-flex items-center gap-1.5">
                <Calendar className="h-4 w-4 text-[#F5D28B]" />
                {dest.historical_period}
              </span>
              <span className="inline-flex items-center gap-1.5">
                <Clock className="h-4 w-4 text-[#F5D28B]" />
                Suggested visit: {dest.suggested_duration_hours} hrs
              </span>
            </div>
          </div>
        </div>

        {/* Action Bar */}
        <div className="flex flex-wrap items-center justify-between gap-3 border-t border-[#E6DCCB] bg-[#F8F3E8] px-6 py-4">
          <div className="flex flex-wrap gap-2.5">
            <Link
              to={`/ai-guide?destinationId=${dest.id}`}
              className="inline-flex items-center gap-2 rounded-xl bg-[#A64B2A] px-4 py-2.5 text-xs font-semibold text-white shadow-xs transition hover:bg-[#8A3B1E]"
            >
              <MessageSquareText className="h-4 w-4" />
              Ask AI About This Place
            </Link>
            <button
              type="button"
              onClick={() => setShowAudio(!showAudio)}
              className="inline-flex items-center gap-2 rounded-xl bg-[#B8862D] px-4 py-2.5 text-xs font-semibold text-white shadow-xs transition hover:bg-[#94681C]"
            >
              <Volume2 className="h-4 w-4" />
              Listen to History
            </button>
            <Link
              to={`/map?focus=${dest.slug}`}
              className="inline-flex items-center gap-2 rounded-xl border border-[#DCD0BC] bg-white px-4 py-2.5 text-xs font-semibold text-[#231F1B] hover:border-[#B8862D]"
            >
              <Compass className="h-4 w-4 text-[#B8862D]" />
              Explore on Map
            </Link>
          </div>

          <div className="flex items-center gap-2.5">
            <button
              type="button"
              onClick={handleFavourite}
              className={`inline-flex items-center gap-1.5 rounded-xl border px-3.5 py-2 text-xs font-semibold transition ${
                dest.is_favourite
                  ? 'border-[#A64B2A] bg-[#A64B2A] text-white'
                  : 'border-[#DCD0BC] bg-white text-[#231F1B] hover:border-[#A64B2A]'
              }`}
            >
              <Heart className={`h-4 w-4 ${dest.is_favourite ? 'fill-current' : ''}`} />
              {dest.is_favourite ? 'Saved' : 'Add to Favourites'}
            </button>
            <button
              type="button"
              onClick={handleShare}
              className="inline-flex items-center gap-1.5 rounded-xl border border-[#DCD0BC] bg-white px-3.5 py-2 text-xs font-semibold text-[#231F1B] hover:border-[#B8862D]"
            >
              <Share2 className="h-4 w-4" />
              {shareMsg || 'Share'}
            </button>
          </div>
        </div>
      </div>

      {showAudio && (
        <div className="mt-5">
          <AudioNarrator
            text={narrationScript}
            title={`Narrated History: ${dest.name}`}
            defaultLanguage={user?.preferred_language || 'English'}
          />
        </div>
      )}

      {/* Main Content Grid */}
      <div className="mt-8 grid gap-8 lg:grid-cols-3">
        <div className="space-y-8 lg:col-span-2">
          {/* Historical Introduction */}
          <section className="rounded-2xl border border-[#E6DCCB] bg-white p-6 shadow-xs">
            <h2 className="flex items-center gap-2 font-serif-display text-2xl font-bold text-[#231F1B]">
              <BookOpen className="h-5 w-5 text-[#B8862D]" />
              Historical Introduction
            </h2>
            <p className="mt-3 text-sm leading-7 text-[#3B342D]">{dest.detailed_history}</p>
          </section>

          {/* Historical Timeline */}
          {dest.historical_timeline.length > 0 && (
            <section className="rounded-2xl border border-[#E6DCCB] bg-white p-6 shadow-xs">
              <h2 className="font-serif-display text-2xl font-bold text-[#231F1B]">
                Historical Timeline
              </h2>
              <div className="mt-4 space-y-4 border-l-2 border-[#B8862D]/40 pl-5">
                {dest.historical_timeline.map((item, idx) => (
                  <div key={idx} className="relative">
                    <span className="absolute -left-[27px] top-1.5 h-3 w-3 rounded-full bg-[#B8862D]" />
                    <p className="text-xs font-bold uppercase tracking-wider text-[#A64B2A]">
                      {item.year}
                    </p>
                    <p className="mt-0.5 text-sm text-[#3B342D]">{item.event}</p>
                  </div>
                ))}
              </div>
            </section>
          )}

          {/* Architecture & Design */}
          <section className="rounded-2xl border border-[#E6DCCB] bg-white p-6 shadow-xs">
            <h2 className="flex items-center gap-2 font-serif-display text-2xl font-bold text-[#231F1B]">
              <Landmark className="h-5 w-5 text-[#B8862D]" />
              Architecture &amp; Design
            </h2>
            <p className="mt-3 text-sm leading-7 text-[#3B342D]">{dest.architecture}</p>
          </section>

          {/* Cultural Significance & Events */}
          <section className="rounded-2xl border border-[#E6DCCB] bg-white p-6 shadow-xs">
            <h2 className="font-serif-display text-2xl font-bold text-[#231F1B]">
              Cultural Significance &amp; Key Events
            </h2>
            <p className="mt-3 text-sm leading-7 text-[#3B342D]">{dest.cultural_significance}</p>
            {dest.important_events.length > 0 && (
              <ul className="mt-4 list-disc space-y-1.5 pl-5 text-sm text-[#5E544A]">
                {dest.important_events.map((ev, i) => (
                  <li key={i}>{ev}</li>
                ))}
              </ul>
            )}
          </section>

          {/* Interesting Facts */}
          {dest.interesting_facts.length > 0 && (
            <section className="rounded-2xl border border-[#E6DCCB] bg-[#F8F3E8] p-6">
              <h2 className="flex items-center gap-2 font-serif-display text-2xl font-bold text-[#231F1B]">
                <Sparkles className="h-5 w-5 text-[#A64B2A]" />
                Interesting Verified Facts
              </h2>
              <ul className="mt-3 space-y-2.5">
                {dest.interesting_facts.map((fact, idx) => (
                  <li key={idx} className="flex gap-2.5 text-sm text-[#3B342D]">
                    <span className="mt-1 h-2 w-2 shrink-0 rounded-full bg-[#B8862D]" />
                    <span>{fact}</span>
                  </li>
                ))}
              </ul>
            </section>
          )}
        </div>

        {/* Right Sidebar */}
        <div className="space-y-6">
          {/* Embedded Map */}
          <div className="overflow-hidden rounded-2xl border border-[#E6DCCB] bg-white shadow-xs">
            <div ref={mapContainerRef} className="h-56 w-full" />
            <div className="flex items-center justify-between px-4 py-3 text-xs text-[#5E544A]">
              <span>
                {dest.latitude.toFixed(4)}° N, {dest.longitude.toFixed(4)}° E
              </span>
              <a
                href={`https://www.google.com/maps/search/?api=1&query=${dest.latitude},${dest.longitude}`}
                target="_blank"
                rel="noreferrer"
                className="inline-flex items-center gap-1 font-semibold text-[#A64B2A] hover:underline"
              >
                Directions <ExternalLink className="h-3 w-3" />
              </a>
            </div>
          </div>

          {/* Visitor Info */}
          <div className="rounded-2xl border border-[#E6DCCB] bg-white p-5 shadow-xs">
            <h3 className="flex items-center gap-2 font-serif-display text-xl font-bold text-[#231F1B]">
              <Info className="h-4 w-4 text-[#B8862D]" />
              Visitor Information
            </h3>
            <dl className="mt-3 space-y-2.5 text-xs">
              {Object.entries(dest.visitor_info).map(([k, v]) => (
                <div key={k} className="border-b border-[#F3ECE0] pb-2 last:border-none">
                  <dt className="font-semibold uppercase tracking-wider text-[#7B5E47]">
                    {k.replace(/_/g, ' ')}
                  </dt>
                  <dd className="mt-0.5 text-sm text-[#231F1B]">{v}</dd>
                </div>
              ))}
            </dl>
          </div>

          {/* Nearby Attractions */}
          {dest.nearby_attractions.length > 0 && (
            <div className="rounded-2xl border border-[#E6DCCB] bg-white p-5 shadow-xs">
              <h3 className="font-serif-display text-xl font-bold text-[#231F1B]">
                Nearby Attractions
              </h3>
              <div className="mt-3 space-y-3">
                {dest.nearby_attractions.map((nb, idx) => (
                  <div key={idx} className="rounded-xl bg-[#FAF6EE] p-3">
                    <div className="flex items-center justify-between">
                      <span className="text-sm font-semibold text-[#231F1B]">{nb.name}</span>
                      <span className="text-xs font-semibold text-[#A64B2A]">
                        {nb.distance_km} km
                      </span>
                    </div>
                    <p className="mt-1 text-xs text-[#5E544A]">{nb.description}</p>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Sources & References */}
          {dest.sources.length > 0 && (
            <div className="rounded-2xl border border-[#E6DCCB] bg-white p-5 shadow-xs">
              <h3 className="font-serif-display text-xl font-bold text-[#231F1B]">
                Sources &amp; References
              </h3>
              <ul className="mt-3 space-y-2 text-xs">
                {dest.sources.map((src, idx) => (
                  <li key={idx} className="text-[#5E544A]">
                    <p className="font-semibold text-[#231F1B]">{src.title}</p>
                    {src.publisher && <p>{src.publisher}</p>}
                    {src.url && (
                      <a
                        href={src.url}
                        target="_blank"
                        rel="noreferrer"
                        className="inline-flex items-center gap-1 text-[#A64B2A] hover:underline"
                      >
                        Reference Link <ExternalLink className="h-3 w-3" />
                      </a>
                    )}
                  </li>
                ))}
              </ul>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
