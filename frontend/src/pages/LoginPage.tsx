import React, { useState } from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import { Landmark, Loader2 } from 'lucide-react';
import { useAuth } from '../context/AuthContext';

export const LoginPage: React.FC = () => {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const { login } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();
  const from = (location.state as { from?: string } | null)?.from || '/dashboard';

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    try {
      const user = await login(email, password);
      navigate(user.role === 'admin' && from === '/dashboard' ? '/admin' : from, {
        replace: true,
      });
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Login failed.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="mx-auto flex min-h-[75vh] max-w-md items-center px-4 py-12">
      <div className="w-full rounded-3xl border border-[#E6DCCB] bg-white p-8 shadow-sm">
        <div className="text-center">
          <span className="mx-auto inline-flex h-12 w-12 items-center justify-center rounded-2xl bg-[#B8862D] text-white">
            <Landmark className="h-6 w-6" />
          </span>
          <h1 className="mt-4 font-serif-display text-3xl font-bold text-[#231F1B]">
            Welcome Back
          </h1>
          <p className="mt-1 text-xs text-[#5E544A]">
            Sign in to access saved destinations, itineraries, and quiz history.
          </p>
        </div>

        <form onSubmit={handleSubmit} className="mt-6 space-y-4">
          <div>
            <label className="block text-xs font-bold uppercase text-[#7B5E47]">Email</label>
            <input
              type="email"
              required
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="you@example.com"
              className="mt-1 w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3.5 py-2.5 text-sm focus:border-[#B8862D] focus:outline-none"
            />
          </div>
          <div>
            <label className="block text-xs font-bold uppercase text-[#7B5E47]">Password</label>
            <input
              type="password"
              required
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="••••••••"
              className="mt-1 w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3.5 py-2.5 text-sm focus:border-[#B8862D] focus:outline-none"
            />
          </div>

          {error && (
            <div className="rounded-xl bg-red-50 px-3 py-2 text-xs text-red-700">{error}</div>
          )}

          <button
            type="submit"
            disabled={loading}
            className="flex w-full items-center justify-center gap-2 rounded-xl bg-[#A64B2A] py-3 text-sm font-semibold text-white hover:bg-[#8A3B1E]"
          >
            {loading && <Loader2 className="h-4 w-4 animate-spin" />}
            Sign In
          </button>
        </form>

        <div className="mt-5 rounded-2xl bg-[#FAF6EE] p-3.5 text-xs text-[#5E544A]">
          <p className="font-semibold text-[#231F1B]">Demo Accounts for Evaluation:</p>
          <div className="mt-2 flex gap-2">
            <button
              type="button"
              onClick={() => {
                setEmail('explorer@heritageguide.in');
                setPassword('Heritage@123');
              }}
              className="flex-1 rounded-lg border border-[#DCD0BC] bg-white px-2.5 py-1.5 font-medium hover:border-[#B8862D]"
            >
              Fill Explorer
            </button>
            <button
              type="button"
              onClick={() => {
                setEmail('admin@heritageguide.in');
                setPassword('Admin@Heritage123');
              }}
              className="flex-1 rounded-lg border border-[#DCD0BC] bg-white px-2.5 py-1.5 font-medium hover:border-[#B8862D]"
            >
              Fill Admin
            </button>
          </div>
        </div>

        <p className="mt-5 text-center text-xs text-[#5E544A]">
          New to Heritage Guide?{' '}
          <Link to="/register" className="font-semibold text-[#A64B2A] hover:underline">
            Create an account
          </Link>
        </p>
      </div>
    </div>
  );
};
