import { useCallback, useEffect, useRef, useState } from 'react';

const LANG_BCP47: Record<string, string> = {
  English: 'en-IN',
  Hindi: 'hi-IN',
  Kannada: 'kn-IN',
  Tamil: 'ta-IN',
  Telugu: 'te-IN',
  Marathi: 'mr-IN',
  Bengali: 'bn-IN',
};

export function useSpeechSynthesis() {
  const [isSupported] = useState<boolean>(
    typeof window !== 'undefined' && 'speechSynthesis' in window
  );
  const [isPlaying, setIsPlaying] = useState(false);
  const [isPaused, setIsPaused] = useState(false);
  const [rate, setRate] = useState(1.0);
  const [language, setLanguage] = useState('English');
  const currentTextRef = useRef<string>('');

  const stop = useCallback(() => {
    if (!isSupported) return;
    window.speechSynthesis.cancel();
    setIsPlaying(false);
    setIsPaused(false);
  }, [isSupported]);

  const speak = useCallback(
    (text: string, overrideLang?: string, overrideRate?: number) => {
      if (!isSupported || !text.trim()) return;
      window.speechSynthesis.cancel();

      const cleanText = text
        .replace(/#{1,6}\s*/g, '')
        .replace(/\*\*/g, '')
        .replace(/\*/g, '')
        .trim();
      currentTextRef.current = cleanText;

      const utterance = new SpeechSynthesisUtterance(cleanText);
      const targetLang = overrideLang || language;
      const bcp = LANG_BCP47[targetLang] || 'en-IN';
      utterance.lang = bcp;
      utterance.rate = overrideRate ?? rate;

      const voices = window.speechSynthesis.getVoices();
      const matchedVoice =
        voices.find((v) => v.lang.toLowerCase() === bcp.toLowerCase()) ||
        voices.find((v) => v.lang.toLowerCase().startsWith(bcp.split('-')[0].toLowerCase()));
      if (matchedVoice) {
        utterance.voice = matchedVoice;
      }

      utterance.onstart = () => {
        setIsPlaying(true);
        setIsPaused(false);
      };
      utterance.onend = () => {
        setIsPlaying(false);
        setIsPaused(false);
      };
      utterance.onerror = () => {
        setIsPlaying(false);
        setIsPaused(false);
      };

      window.speechSynthesis.speak(utterance);
    },
    [isSupported, language, rate]
  );

  const togglePause = useCallback(() => {
    if (!isSupported) return;
    if (window.speechSynthesis.paused) {
      window.speechSynthesis.resume();
      setIsPaused(false);
    } else if (window.speechSynthesis.speaking) {
      window.speechSynthesis.pause();
      setIsPaused(true);
    }
  }, [isSupported]);

  useEffect(() => {
    return () => {
      if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
        window.speechSynthesis.cancel();
      }
    };
  }, []);

  return {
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
  };
}

export function useSpeechRecognition(onResult: (transcript: string) => void) {
  const SpeechRecognitionAPI =
    typeof window !== 'undefined'
      ? (window as unknown as Record<string, unknown>).SpeechRecognition ||
        (window as unknown as Record<string, unknown>).webkitSpeechRecognition
      : null;

  const isSupported = Boolean(SpeechRecognitionAPI);
  const [listening, setListening] = useState(false);

  const startListening = useCallback(
    (language = 'English') => {
      if (!SpeechRecognitionAPI) return;
      const Rec = SpeechRecognitionAPI as new () => {
        lang: string;
        interimResults: boolean;
        maxAlternatives: number;
        onstart: () => void;
        onend: () => void;
        onerror: () => void;
        onresult: (event: { results: ArrayLike<ArrayLike<{ transcript: string }>> }) => void;
        start: () => void;
      };
      const recognition = new Rec();
      recognition.lang = LANG_BCP47[language] || 'en-IN';
      recognition.interimResults = false;
      recognition.maxAlternatives = 1;
      recognition.onstart = () => setListening(true);
      recognition.onend = () => setListening(false);
      recognition.onerror = () => setListening(false);
      recognition.onresult = (event) => {
        const transcript = event.results?.[0]?.[0]?.transcript;
        if (transcript) {
          onResult(transcript);
        }
      };
      recognition.start();
    },
    [SpeechRecognitionAPI, onResult]
  );

  return { isSupported, listening, startListening };
}
