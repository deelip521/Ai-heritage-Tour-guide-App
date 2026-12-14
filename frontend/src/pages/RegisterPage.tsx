import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { Landmark, Loader2 } from 'lucide-react';
import { useAuth } from '../context/AuthContext';

export const RegisterPage: React.FC = () => {
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [language, setLanguage] = useState('English');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const { register } = useAuth();
  const navigate = useNavigate();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    try {
      await register({
        name,
        email,
        password,
        preferred_language: language,
        interests: ['History', 'Architecture'],
      });
      navigate('/dashboard', { replace: true });
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Registration failed.');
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
            Join Heritage Guide
          </h1>
          <p className="mt-1 text-xs text-[#5E544A]">
            Save monuments, track quiz mastery, and craft personalized AI itineraries.
          </p>
        </div>

        <form onSubmit={handleSubmit} className="mt-6 space-y-4">
          <div>
            <label className="block text-xs font-bold uppercase text-[#7B5E47]">Full Name</label>
            <input
              type="text"
              required
              minLength={2}
              value={name}
              onChange={(e) => setName(e.target.value)}
              placeholder="Ananya Rao"
              className="mt-1 w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3.5 py-2.5 text-sm focus:border-[#B8862D] focus:outline-none"
            />
          </div>
          <div>
            <label className="block text-xs font-bold uppercase text-[#7B5E47]">Email</label>
            <input
              type="email"
              required
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="ananya@example.com"
              className="mt-1 w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3.5 py-2.5 text-sm focus:border-[#B8862D] focus:outline-none"
            />
          </div>
          <div>
            <label className="block text-xs font-bold uppercase text-[#7B5E47]">Password</label>
            <input
              type="password"
              required
              minLength={6}
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="Minimum 6 characters"
              className="mt-1 w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3.5 py-2.5 text-sm focus:border-[#B8862D] focus:outline-none"
            />
          </div>
          <div>
            <label className="block text-xs font-bold uppercase text-[#7B5E47]">
              Preferred AI Language
            </label>
            <select
              value={language}
              onChange={(e) => setLanguage(e.target.value)}
              className="mt-1 w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3.5 py-2.5 text-sm"
            >
              {['English', 'Hindi', 'Kannada', 'Tamil', 'Telugu', 'Marathi', 'Bengali'].map(
                (l) => (
                  <option key={l} value={l}>
                    {l}
                  </option>
                )
              )}
            </select>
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
            Create Account
          </button>
        </form>

        <p className="mt-5 text-center text-xs text-[#5E544A]">
          Already have an account?{' '}
          <Link to="/login" className="font-semibold text-[#A64B2A] hover:underline">
            Sign in
          </Link>
        </p>
      </div>
    </div>
  );
};
