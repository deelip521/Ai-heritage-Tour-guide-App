import React, { useState } from 'react';
import { Landmark } from 'lucide-react';

interface HeritageImageProps {
  src: string;
  alt: string;
  className?: string;
}

export const HeritageImage: React.FC<HeritageImageProps> = ({ src, alt, className = '' }) => {
  const [failed, setFailed] = useState(false);

  if (failed || !src) {
    return (
      <div
        className={`relative flex flex-col items-center justify-center overflow-hidden bg-gradient-to-br from-[#F3ECE0] via-[#E8DAC2] to-[#D7C29E] text-[#7B5E47] ${className}`}
      >
        <svg
          viewBox="0 0 200 120"
          aria-hidden="true"
          className="absolute inset-0 h-full w-full opacity-20"
          preserveAspectRatio="xMidYMid slice"
        >
          <path
            d="M20,120 L20,65 Q100,5 180,65 L180,120 Z"
            fill="none"
            stroke="#7B5E47"
            strokeWidth="2.5"
          />
          <path
            d="M45,120 L45,72 Q100,25 155,72 L155,120 Z"
            fill="none"
            stroke="#94681C"
            strokeWidth="1.5"
          />
        </svg>
        <Landmark className="relative z-10 mb-2 h-9 w-9 text-[#94681C] opacity-85" />
        <span className="relative z-10 line-clamp-2 px-5 text-center font-serif-display text-base font-bold text-[#3B342D]">
          {alt}
        </span>
      </div>
    );
  }

  return (
    <img
      src={src}
      alt={alt}
      loading="lazy"
      onError={() => setFailed(true)}
      className={className}
    />
  );
};
