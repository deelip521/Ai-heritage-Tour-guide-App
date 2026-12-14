import React from 'react';
import { Link } from 'react-router-dom';
import { Clock, Heart, MapPin, ArrowRight } from 'lucide-react';
import type { DestinationSummary } from '../types';
import { HeritageImage } from './HeritageImage';

interface DestinationCardProps {
  destination: DestinationSummary;
  onToggleFavourite?: (destination: DestinationSummary) => void;
}

export const DestinationCard: React.FC<DestinationCardProps> = ({
  destination,
  onToggleFavourite,
}) => {
  return (
    <article className="group flex flex-col overflow-hidden rounded-2xl border border-[#E6DCCB] bg-white shadow-sm transition duration-300 hover:-translate-y-0.5 hover:shadow-md">
      <div className="relative h-52 w-full overflow-hidden bg-[#EFE6D5]">
        <HeritageImage
          src={destination.image_url}
          alt={destination.name}
          className="h-full w-full object-cover transition duration-500 group-hover:scale-105"
        />
        <div className="absolute inset-0 bg-gradient-to-t from-black/45 via-transparent to-transparent" />
        <div className="absolute left-3 top-3 flex flex-wrap gap-1.5">
          <span className="rounded-full bg-[#FAF6EE]/95 px-2.5 py-1 text-[11px] font-semibold text-[#7B5E47] shadow-sm">
            {destination.category}
          </span>
        </div>
        {onToggleFavourite && (
          <button
            type="button"
            onClick={(e) => {
              e.preventDefault();
              onToggleFavourite(destination);
            }}
            aria-label={destination.is_favourite ? 'Remove from favourites' : 'Save to favourites'}
            className={`absolute right-3 top-3 inline-flex h-9 w-9 items-center justify-center rounded-full shadow-sm transition ${
              destination.is_favourite
                ? 'bg-[#A64B2A] text-white'
                : 'bg-white/90 text-[#5E544A] hover:bg-white hover:text-[#A64B2A]'
            }`}
          >
            <Heart className={`h-4 w-4 ${destination.is_favourite ? 'fill-current' : ''}`} />
          </button>
        )}
        <div className="absolute bottom-3 left-3 right-3 flex items-center justify-between text-xs text-white/95">
          <span className="inline-flex items-center gap-1 font-medium drop-shadow">
            <MapPin className="h-3.5 w-3.5 text-[#F5D28B]" />
            {destination.city}, {destination.state}
          </span>
          <span className="inline-flex items-center gap-1 rounded-full bg-black/40 px-2 py-0.5 text-[11px] backdrop-blur-xs">
            <Clock className="h-3 w-3" />
            {destination.suggested_duration_hours}h
          </span>
        </div>
      </div>

      <div className="flex flex-1 flex-col p-5">
        <p className="text-xs font-semibold uppercase tracking-wider text-[#B8862D]">
          {destination.historical_period}
        </p>
        <h3 className="mt-1 font-serif-display text-2xl font-bold leading-snug text-[#231F1B]">
          {destination.name}
        </h3>
        <p className="mt-2 line-clamp-3 flex-1 text-sm leading-relaxed text-[#5E544A]">
          {destination.short_description}
        </p>

        <div className="mt-4 flex items-center justify-between border-t border-[#F0E8D8] pt-3.5">
          <Link
            to={`/destinations/${destination.slug}`}
            className="inline-flex items-center gap-1.5 text-sm font-semibold text-[#A64B2A] transition hover:text-[#82371B]"
          >
            View Details
            <ArrowRight className="h-4 w-4 transition-transform group-hover:translate-x-0.5" />
          </Link>
          {destination.unesco_status && (
            <span className="rounded-md bg-[#F5EBD6] px-2 py-0.5 text-[11px] font-semibold text-[#94681C]">
              UNESCO
            </span>
          )}
        </div>
      </div>
    </article>
  );
};
