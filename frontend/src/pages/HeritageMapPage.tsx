import React, { useEffect, useRef, useState } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import L from 'leaflet';
import {
  Compass,
  ExternalLink,
  LocateFixed,
  MapPin,
  MessageSquareText,
  Search,
} from 'lucide-react';
import { api } from '../services/api';
import type { MapLocation, NearbyMapLocation } from '../types';
import { HeritageImage } from '../components/HeritageImage';

export const HeritageMapPage: React.FC = () => {
  const [searchParams] = useSearchParams();
  const focusSlug = searchParams.get('focus');

  const [locations, setLocations] = useState<MapLocation[]>([]);
  const [selected, setSelected] = useState<MapLocation | null>(null);
  const [nearby, setNearby] = useState<NearbyMapLocation[]>([]);
  const [search, setSearch] = useState('');
  const [category, setCategory] = useState('all');
  const [geoStatus, setGeoStatus] = useState('');

  const mapRef = useRef<HTMLDivElement | null>(null);
  const leafletMapRef = useRef<L.Map | null>(null);
  const markersLayerRef = useRef<L.LayerGroup | null>(null);

  useEffect(() => {
    api
      .getMapLocations({ search: search.trim() || undefined, category })
      .then((res) => {
        setLocations(res.locations);
        if (focusSlug) {
          const match = res.locations.find((l) => l.slug === focusSlug);
          if (match) setSelected(match);
        } else if (!selected && res.locations.length > 0) {
          setSelected(res.locations[0]);
        }
      })
      .catch(() => {});
  }, [search, category, focusSlug]);

  useEffect(() => {
    if (!mapRef.current || leafletMapRef.current) return;
    const map = L.map(mapRef.current).setView([20.5937, 78.9629], 5);
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
      attribution: '&copy; OpenStreetMap contributors',
    }).addTo(map);
    const layer = L.layerGroup().addTo(map);
    leafletMapRef.current = map;
    markersLayerRef.current = layer;

    return () => {
      map.remove();
      leafletMapRef.current = null;
      markersLayerRef.current = null;
    };
  }, []);

  useEffect(() => {
    const map = leafletMapRef.current;
    const layer = markersLayerRef.current;
    if (!map || !layer) return;

    layer.clearLayers();
    locations.forEach((loc) => {
      const isSelected = selected?.id === loc.id;
      const marker = L.circleMarker([loc.latitude, loc.longitude], {
        radius: isSelected ? 10 : 7,
        fillColor: isSelected ? '#A64B2A' : '#B8862D',
        color: '#FFFFFF',
        weight: 2,
        fillOpacity: 0.92,
      });
      marker.bindTooltip(`${loc.name} (${loc.city})`, { direction: 'top' });
      marker.on('click', () => {
        setSelected(loc);
        map.setView([loc.latitude, loc.longitude], 10, { animate: true });
      });
      marker.addTo(layer);
    });
  }, [locations, selected]);

  useEffect(() => {
    if (selected && leafletMapRef.current && focusSlug === selected.slug) {
      leafletMapRef.current.setView([selected.latitude, selected.longitude], 11);
    }
  }, [selected, focusSlug]);

  const handleFindNearMe = () => {
    if (!navigator.geolocation) {
      setGeoStatus('Geolocation is not supported in this browser.');
      return;
    }
    setGeoStatus('Locating your coordinates...');
    navigator.geolocation.getCurrentPosition(
      async (pos) => {
        const { latitude, longitude } = pos.coords;
        setGeoStatus(`Centered near ${latitude.toFixed(2)}°N, ${longitude.toFixed(2)}°E`);
        leafletMapRef.current?.setView([latitude, longitude], 7);
        try {
          const res = await api.getNearbyLocations(latitude, longitude, 1000);
          setNearby(res.nearby);
        } catch {
          setGeoStatus('Could not fetch nearby monuments.');
        }
      },
      () => {
        setGeoStatus('Location permission denied. Showing default Indian heritage map.');
      }
    );
  };

  return (
    <div className="mx-auto max-w-7xl px-4 py-8 sm:px-6 lg:px-8">
      <div className="flex flex-wrap items-end justify-between gap-4 border-b border-[#E6DCCB] pb-6">
        <div>
          <p className="text-xs font-bold uppercase tracking-widest text-[#B8862D]">
            OpenStreetMap Geospatial Explorer
          </p>
          <h1 className="mt-1 font-serif-display text-3xl font-bold text-[#231F1B] sm:text-4xl">
            Interactive Heritage Map
          </h1>
        </div>

        <div className="flex flex-wrap items-center gap-2.5">
          <div className="flex items-center gap-2 rounded-xl border border-[#DCD0BC] bg-white px-3 py-2">
            <Search className="h-4 w-4 text-[#7B5E47]" />
            <input
              type="text"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder="Filter map sites..."
              className="w-40 bg-transparent text-xs focus:outline-none"
            />
          </div>
          <select
            aria-label="Filter map by category"
            value={category}
            onChange={(e) => setCategory(e.target.value)}
            className="rounded-xl border border-[#DCD0BC] bg-white px-3 py-2 text-xs font-medium text-[#231F1B]"
          >
            <option value="all">All Categories</option>
            <option value="Ancient Temples">Ancient Temples</option>
            <option value="Forts and Palaces">Forts and Palaces</option>
            <option value="Archaeological Sites">Archaeological Sites</option>
            <option value="UNESCO World Heritage Sites">UNESCO Sites</option>
            <option value="Historical Monuments">Historical Monuments</option>
            <option value="Museums">Museums</option>
          </select>
          <button
            type="button"
            onClick={handleFindNearMe}
            className="inline-flex items-center gap-1.5 rounded-xl bg-[#A64B2A] px-4 py-2 text-xs font-semibold text-white hover:bg-[#8A3B1E]"
          >
            <LocateFixed className="h-4 w-4" />
            Near My Location
          </button>
        </div>
      </div>

      {geoStatus && (
        <p className="mt-3 text-xs font-medium text-[#7B5E47]">{geoStatus}</p>
      )}

      <div className="mt-6 grid gap-6 lg:grid-cols-12">
        {/* Map Canvas */}
        <div className="overflow-hidden rounded-3xl border border-[#E6DCCB] bg-white shadow-sm lg:col-span-8">
          <div ref={mapRef} className="h-[540px] w-full" />
        </div>

        {/* Side Panel */}
        <div className="space-y-5 lg:col-span-4">
          {selected && (
            <div className="overflow-hidden rounded-3xl border border-[#E6DCCB] bg-white shadow-sm">
              <div className="h-44 overflow-hidden bg-[#EFE6D5]">
                <HeritageImage
                  src={selected.image_url}
                  alt={selected.name}
                  className="h-full w-full object-cover"
                />
              </div>
              <div className="p-5">
                <span className="text-[11px] font-bold uppercase tracking-wider text-[#B8862D]">
                  {selected.category}
                </span>
                <h2 className="mt-1 font-serif-display text-2xl font-bold text-[#231F1B]">
                  {selected.name}
                </h2>
                <p className="mt-1 flex items-center gap-1 text-xs text-[#7B5E47]">
                  <MapPin className="h-3.5 w-3.5 text-[#A64B2A]" />
                  {selected.city}, {selected.state}
                </p>
                <p className="mt-3 text-xs leading-relaxed text-[#5E544A]">
                  {selected.short_description}
                </p>

                {selected.nearby_attractions.length > 0 && (
                  <div className="mt-4 rounded-xl bg-[#FAF6EE] p-3">
                    <p className="text-[11px] font-bold uppercase text-[#7B5E47]">
                      Nearby Attractions
                    </p>
                    <ul className="mt-1.5 space-y-1 text-xs text-[#3B342D]">
                      {selected.nearby_attractions.slice(0, 3).map((n, i) => (
                        <li key={i} className="flex justify-between">
                          <span>{n.name}</span>
                          <span className="font-semibold text-[#A64B2A]">{n.distance_km} km</span>
                        </li>
                      ))}
                    </ul>
                  </div>
                )}

                <div className="mt-4 flex flex-wrap gap-2">
                  <Link
                    to={`/destinations/${selected.slug}`}
                    className="inline-flex items-center gap-1 rounded-xl bg-[#B8862D] px-3.5 py-2 text-xs font-semibold text-white"
                  >
                    <Compass className="h-3.5 w-3.5" />
                    Details
                  </Link>
                  <Link
                    to={`/ai-guide?destinationId=${selected.id}`}
                    className="inline-flex items-center gap-1 rounded-xl bg-[#A64B2A] px-3.5 py-2 text-xs font-semibold text-white"
                  >
                    <MessageSquareText className="h-3.5 w-3.5" />
                    Ask AI
                  </Link>
                  <a
                    href={selected.google_maps_url}
                    target="_blank"
                    rel="noreferrer"
                    className="inline-flex items-center gap-1 rounded-xl border border-[#DCD0BC] bg-white px-3 py-2 text-xs font-semibold text-[#231F1B]"
                  >
                    Navigate <ExternalLink className="h-3 w-3" />
                  </a>
                </div>
              </div>
            </div>
          )}

          {nearby.length > 0 && (
            <div className="rounded-2xl border border-[#E6DCCB] bg-white p-4 shadow-xs">
              <h3 className="font-serif-display text-lg font-bold text-[#231F1B]">
                Nearest Monuments to You
              </h3>
              <div className="mt-3 space-y-2 max-h-56 overflow-y-auto">
                {nearby.map((item) => (
                  <Link
                    key={item.id}
                    to={`/destinations/${item.slug}`}
                    className="flex items-center justify-between rounded-xl bg-[#FAF6EE] px-3 py-2 text-xs hover:bg-[#F5EBD6]"
                  >
                    <span className="font-semibold text-[#231F1B]">{item.name}</span>
                    <span className="font-bold text-[#A64B2A]">{item.distance_km} km</span>
                  </Link>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
