import React from 'react';
import { Pause, Play, Square, Volume2 } from 'lucide-react';
import { useSpeechSynthesis } from '../hooks/useSpeech';

interface AudioNarratorProps {
  text: string;
  title?: string;
  defaultLanguage?: string;
}

const LANGUAGES = ['English', 'Hindi', 'Kannada', 'Tamil', 'Telugu', 'Marathi'];
const SPEEDS = [0.85, 1.0, 1.25, 1.5];

export const AudioNarrator: React.FC<AudioNarratorProps> = ({
  text,
  title = 'Audio Heritage Narration',
  defaultLanguage = 'English',
}) => {
  const {
    isSupported,
    isPlaying,
    isPaused,
    rate,
    setRate,
    language,
    setLanguage,
    speak,
    togglePause,
    stop,
  } = useSpeechSynthesis();

  React.useEffect(() => {
    setLanguage(defaultLanguage);
  }, [defaultLanguage, setLanguage]);

  if (!isSupported) {
    return (
      <div className="rounded-xl border border-[#E6DCCB] bg-[#F3ECE0] px-4 py-3 text-xs text-[#5E544A]">
        Audio narration requires a browser with Web Speech Synthesis support.
      </div>
    );
  }

  return (
    <div className="rounded-2xl border border-[#E6DCCB] bg-[#F8F3E8] p-4 shadow-sm">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="flex items-center gap-2.5">
          <span className="inline-flex h-9 w-9 items-center justify-center rounded-full bg-[#B8862D]/15 text-[#94681C]">
            <Volume2 className="h-4 w-4" />
          </span>
          <div>
            <p className="text-sm font-semibold text-[#231F1B]">{title}</p>
            <p className="text-xs text-[#5E544A]">
              {isPlaying
                ? isPaused
                  ? 'Narration paused'
                  : 'Playing narrated heritage history...'
                : 'Listen via SpeechSynthesis'}
            </p>
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <select
            aria-label="Narration language"
            value={language}
            onChange={(e) => {
              setLanguage(e.target.value);
              if (isPlaying) speak(text, e.target.value, rate);
            }}
            className="rounded-lg border border-[#DCD0BC] bg-white px-2.5 py-1.5 text-xs font-medium text-[#231F1B] focus:border-[#B8862D] focus:outline-none"
          >
            {LANGUAGES.map((l) => (
              <option key={l} value={l}>
                {l}
              </option>
            ))}
          </select>

          <select
            aria-label="Speaking speed"
            value={rate}
            onChange={(e) => {
              const newRate = Number(e.target.value);
              setRate(newRate);
              if (isPlaying) speak(text, language, newRate);
            }}
            className="rounded-lg border border-[#DCD0BC] bg-white px-2.5 py-1.5 text-xs font-medium text-[#231F1B] focus:border-[#B8862D] focus:outline-none"
          >
            {SPEEDS.map((s) => (
              <option key={s} value={s}>
                {s}x
              </option>
            ))}
          </select>

          {!isPlaying ? (
            <button
              type="button"
              onClick={() => speak(text, language, rate)}
              className="inline-flex items-center gap-1.5 rounded-xl bg-[#B8862D] px-3.5 py-1.5 text-xs font-semibold text-white transition hover:bg-[#94681C]"
            >
              <Play className="h-3.5 w-3.5" />
              Play
            </button>
          ) : (
            <>
              <button
                type="button"
                onClick={togglePause}
                className="inline-flex items-center gap-1.5 rounded-xl bg-[#7B5E47] px-3 py-1.5 text-xs font-semibold text-white transition hover:bg-[#614834]"
              >
                {isPaused ? <Play className="h-3.5 w-3.5" /> : <Pause className="h-3.5 w-3.5" />}
                {isPaused ? 'Resume' : 'Pause'}
              </button>
              <button
                type="button"
                onClick={stop}
                className="inline-flex items-center gap-1.5 rounded-xl border border-[#DCD0BC] bg-white px-3 py-1.5 text-xs font-semibold text-[#A64B2A] transition hover:bg-[#FAF6EE]"
              >
                <Square className="h-3.5 w-3.5" />
                Stop
              </button>
            </>
          )}
        </div>
      </div>
    </div>
  );
};
