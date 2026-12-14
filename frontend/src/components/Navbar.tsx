import React, { useState } from 'react';
import { Link, NavLink, useNavigate } from 'react-router-dom';
import {
  Compass,
  Landmark,
  LogOut,
  Map,
  Menu,
  MessageSquareText,
  Route,
  ShieldCheck,
  Sparkles,
  User as UserIcon,
  X,
} from 'lucide-react';
import { useAuth } from '../context/AuthContext';

const NAV_ITEMS = [
  { to: '/explore', label: 'Explore', icon: Compass },
  { to: '/ai-guide', label: 'AI Guide', icon: MessageSquareText },
  { to: '/trip-planner', label: 'Trip Planner', icon: Route },
  { to: '/map', label: 'Heritage Map', icon: Map },
  { to: '/culture', label: 'Culture', icon: Sparkles },
  { to: '/quiz', label: 'Quiz', icon: Landmark },
];

export const Navbar: React.FC = () => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const [mobileOpen, setMobileOpen] = useState(false);

  const handleLogout = () => {
    logout();
    setMobileOpen(false);
    navigate('/');
  };

  return (
    <header className="sticky top-0 z-40 border-b border-[#E6DCCB] bg-[#FAF6EE]/95 backdrop-blur-md">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-4 py-3.5 sm:px-6 lg:px-8">
        <Link to="/" className="flex items-center gap-2.5">
          <span className="flex h-10 w-10 items-center justify-center rounded-xl bg-[#B8862D] text-white shadow-sm">
            <Landmark className="h-5 w-5" />
          </span>
          <div>
            <span className="font-serif-display block text-2xl font-bold leading-none text-[#231F1B]">
              Heritage Guide
            </span>
            <span className="text-[11px] font-medium tracking-wide text-[#7B5E47]">
              AI Cultural Companion
            </span>
          </div>
        </Link>

        {/* Desktop Nav */}
        <nav className="hidden items-center gap-1 lg:flex">
          {NAV_ITEMS.map(({ to, label, icon: Icon }) => (
            <NavLink
              key={to}
              to={to}
              className={({ isActive }) =>
                `inline-flex items-center gap-1.5 rounded-xl px-3 py-2 text-sm font-medium transition ${
                  isActive
                    ? 'bg-[#F5EBD6] text-[#94681C]'
                    : 'text-[#5E544A] hover:bg-[#F3ECE0] hover:text-[#231F1B]'
                }`
              }
            >
              <Icon className="h-4 w-4" />
              {label}
            </NavLink>
          ))}
        </nav>

        {/* Desktop Account */}
        <div className="hidden items-center gap-2.5 lg:flex">
          {user ? (
            <>
              {user.role === 'admin' && (
                <Link
                  to="/admin"
                  className="inline-flex items-center gap-1.5 rounded-xl border border-[#B8862D]/40 bg-[#F5EBD6] px-3 py-2 text-xs font-semibold text-[#94681C] transition hover:bg-[#ebd9b3]"
                >
                  <ShieldCheck className="h-4 w-4" />
                  Admin
                </Link>
              )}
              <Link
                to="/dashboard"
                className="inline-flex items-center gap-2 rounded-xl border border-[#E6DCCB] bg-white px-3.5 py-2 text-sm font-medium text-[#231F1B] transition hover:border-[#B8862D]"
              >
                <UserIcon className="h-4 w-4 text-[#B8862D]" />
                {user.name.split(' ')[0]}
              </Link>
              <button
                type="button"
                onClick={handleLogout}
                title="Logout"
                className="inline-flex h-9 w-9 items-center justify-center rounded-xl border border-[#E6DCCB] bg-white text-[#5E544A] transition hover:text-[#A64B2A]"
              >
                <LogOut className="h-4 w-4" />
              </button>
            </>
          ) : (
            <>
              <Link
                to="/login"
                className="rounded-xl px-3.5 py-2 text-sm font-semibold text-[#5E544A] transition hover:text-[#231F1B]"
              >
                Sign In
              </Link>
              <Link
                to="/register"
                className="rounded-xl bg-[#A64B2A] px-4 py-2 text-sm font-semibold text-white shadow-sm transition hover:bg-[#8A3B1E]"
              >
                Get Started
              </Link>
            </>
          )}
        </div>

        {/* Mobile menu button */}
        <button
          type="button"
          onClick={() => setMobileOpen(!mobileOpen)}
          aria-label="Toggle navigation menu"
          className="inline-flex h-10 w-10 items-center justify-center rounded-xl border border-[#E6DCCB] bg-white text-[#231F1B] lg:hidden"
        >
          {mobileOpen ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
        </button>
      </div>

      {/* Mobile Drawer */}
      {mobileOpen && (
        <div className="border-t border-[#E6DCCB] bg-[#FAF6EE] px-4 py-4 lg:hidden">
          <div className="flex flex-col gap-1.5">
            {NAV_ITEMS.map(({ to, label, icon: Icon }) => (
              <NavLink
                key={to}
                to={to}
                onClick={() => setMobileOpen(false)}
                className={({ isActive }) =>
                  `flex items-center gap-2.5 rounded-xl px-3.5 py-2.5 text-sm font-medium ${
                    isActive ? 'bg-[#F5EBD6] text-[#94681C]' : 'text-[#231F1B]'
                  }`
                }
              >
                <Icon className="h-4 w-4" />
                {label}
              </NavLink>
            ))}
            <div className="my-2 border-t border-[#E6DCCB]" />
            {user ? (
              <>
                <Link
                  to="/dashboard"
                  onClick={() => setMobileOpen(false)}
                  className="flex items-center gap-2.5 rounded-xl px-3.5 py-2.5 text-sm font-semibold text-[#231F1B]"
                >
                  <UserIcon className="h-4 w-4 text-[#B8862D]" />
                  Dashboard ({user.name})
                </Link>
                {user.role === 'admin' && (
                  <Link
                    to="/admin"
                    onClick={() => setMobileOpen(false)}
                    className="flex items-center gap-2.5 rounded-xl px-3.5 py-2.5 text-sm font-semibold text-[#94681C]"
                  >
                    <ShieldCheck className="h-4 w-4" />
                    Admin Panel
                  </Link>
                )}
                <button
                  type="button"
                  onClick={handleLogout}
                  className="flex items-center gap-2.5 rounded-xl px-3.5 py-2.5 text-left text-sm font-semibold text-[#A64B2A]"
                >
                  <LogOut className="h-4 w-4" />
                  Logout
                </button>
              </>
            ) : (
              <div className="flex gap-2 pt-1">
                <Link
                  to="/login"
                  onClick={() => setMobileOpen(false)}
                  className="flex-1 rounded-xl border border-[#DCD0BC] bg-white py-2.5 text-center text-sm font-semibold text-[#231F1B]"
                >
                  Sign In
                </Link>
                <Link
                  to="/register"
                  onClick={() => setMobileOpen(false)}
                  className="flex-1 rounded-xl bg-[#A64B2A] py-2.5 text-center text-sm font-semibold text-white"
                >
                  Register
                </Link>
              </div>
            )}
          </div>
        </div>
      )}
    </header>
  );
};
