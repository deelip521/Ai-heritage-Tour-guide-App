import React from 'react';
import { Link } from 'react-router-dom';
import { Landmark, Mail, MapPin } from 'lucide-react';

export const Footer: React.FC = () => {
  return (
    <footer className="border-t border-[#E6DCCB] bg-[#EFE8DA] text-[#5E544A]">
      <div className="mx-auto max-w-7xl px-4 py-12 sm:px-6 lg:px-8">
        <div className="grid gap-8 md:grid-cols-4">
          <div className="md:col-span-2">
            <div className="flex items-center gap-2.5">
              <span className="flex h-9 w-9 items-center justify-center rounded-xl bg-[#B8862D] text-white">
                <Landmark className="h-5 w-5" />
              </span>
              <span className="font-serif-display text-2xl font-bold text-[#231F1B]">
                Heritage Guide
              </span>
            </div>
            <p className="mt-3 max-w-md text-sm leading-relaxed">
              An intelligent digital companion helping tourists, students, and researchers explore
              India&apos;s timeless monuments, cultural traditions, and regional histories through
              grounded AI guidance and interactive mapping.
            </p>
            <div className="mt-4 flex flex-wrap gap-4 text-xs">
              <span className="inline-flex items-center gap-1.5">
                <MapPin className="h-3.5 w-3.5 text-[#A64B2A]" />
                Bengaluru &amp; New Delhi, India
              </span>
              <span className="inline-flex items-center gap-1.5">
                <Mail className="h-3.5 w-3.5 text-[#A64B2A]" />
                hello@heritageguide.in
              </span>
            </div>
          </div>

          <div>
            <h4 className="text-xs font-bold uppercase tracking-wider text-[#231F1B]">
              Platform
            </h4>
            <ul className="mt-3 space-y-2 text-sm">
              <li><Link to="/explore" className="hover:text-[#A64B2A]">Explore Heritage</Link></li>
              <li><Link to="/ai-guide" className="hover:text-[#A64B2A]">AI Heritage Guide</Link></li>
              <li><Link to="/trip-planner" className="hover:text-[#A64B2A]">AI Trip Planner</Link></li>
              <li><Link to="/map" className="hover:text-[#A64B2A]">Interactive Map</Link></li>
            </ul>
          </div>

          <div>
            <h4 className="text-xs font-bold uppercase tracking-wider text-[#231F1B]">
              Learn &amp; Account
            </h4>
            <ul className="mt-3 space-y-2 text-sm">
              <li><Link to="/culture" className="hover:text-[#A64B2A]">Cultural Discovery</Link></li>
              <li><Link to="/quiz" className="hover:text-[#A64B2A]">Heritage Quizzes</Link></li>
              <li><Link to="/dashboard" className="hover:text-[#A64B2A]">Explorer Dashboard</Link></li>
              <li><Link to="/login" className="hover:text-[#A64B2A]">Sign In / Register</Link></li>
            </ul>
          </div>
        </div>

        <div className="mt-10 flex flex-col items-center justify-between gap-3 border-t border-[#DCD0BC] pt-6 text-xs sm:flex-row">
          <p>© {new Date().getFullYear()} Heritage Guide. Grounded historical knowledge &amp; OpenStreetMap data.</p>
          <p>Designed for Indian heritage tourism with modular support for global destinations.</p>
        </div>
      </div>
    </footer>
  );
};
