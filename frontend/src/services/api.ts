import type {
  AIStatus,
  AdminStats,
  ChatReplyResponse,
  ChatSession,
  CulturalArticle,
  DashboardData,
  DestinationDetail,
  DestinationListResponse,
  DestinationSummary,
  Itinerary,
  KnowledgeDocument,
  MapLocation,
  NearbyMapLocation,
  QuizDetail,
  QuizSubmitResponse,
  QuizSummary,
  TokenResponse,
  User,
} from '../types';

const API_BASE = import.meta.env.VITE_API_URL || '';
const TOKEN_KEY = 'hg_access_token';

export function getStoredToken(): string | null {
  return localStorage.getItem(TOKEN_KEY);
}

export function setStoredToken(token: string | null): void {
  if (token) {
    localStorage.setItem(TOKEN_KEY, token);
  } else {
    localStorage.removeItem(TOKEN_KEY);
  }
}

async function apiRequest<T>(path: string, options: RequestInit = {}): Promise<T> {
  const token = getStoredToken();
  const headers = new Headers(options.headers || {});
  if (!(options.body instanceof FormData) && !headers.has('Content-Type')) {
    headers.set('Content-Type', 'application/json');
  }
  if (token && !headers.has('Authorization')) {
    headers.set('Authorization', `Bearer ${token}`);
  }

  const res = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers,
  });

  if (!res.ok) {
    let message = `Request failed (${res.status})`;
    try {
      const err = await res.json();
      if (typeof err.detail === 'string') {
        message = err.detail;
      } else if (Array.isArray(err.detail) && err.detail[0]?.msg) {
        message = err.detail[0].msg;
      }
    } catch {
      // keep fallback message
    }
    throw new Error(message);
  }

  return res.json() as Promise<T>;
}

export const api = {
  // Auth
  register: (payload: {
    name: string;
    email: string;
    password: string;
    preferred_language?: string;
    interests?: string[];
  }) =>
    apiRequest<TokenResponse>('/api/auth/register', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  login: (payload: { email: string; password: string }) =>
    apiRequest<TokenResponse>('/api/auth/login', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  logout: () => apiRequest<{ message: string }>('/api/auth/logout', { method: 'POST' }),

  getMe: () => apiRequest<User>('/api/auth/me'),

  // Users & Dashboard
  updateProfile: (payload: {
    name?: string;
    preferred_language?: string;
    interests?: string[];
    bio?: string;
  }) =>
    apiRequest<User>('/api/users/profile', {
      method: 'PUT',
      body: JSON.stringify(payload),
    }),

  getDashboard: () => apiRequest<DashboardData>('/api/users/dashboard'),

  // Destinations
  listDestinations: (params: Record<string, string | number | boolean | undefined>) => {
    const qs = new URLSearchParams();
    Object.entries(params).forEach(([k, v]) => {
      if (v !== undefined && v !== '' && v !== 'all') {
        qs.set(k, String(v));
      }
    });
    const queryStr = qs.toString();
    return apiRequest<DestinationListResponse>(
      `/api/destinations${queryStr ? `?${queryStr}` : ''}`
    );
  },

  getDestination: (identifier: string | number) =>
    apiRequest<DestinationDetail>(`/api/destinations/${identifier}`),

  // Favourites
  listFavourites: () => apiRequest<DestinationSummary[]>('/api/favourites'),

  addFavourite: (destinationId: number) =>
    apiRequest<{ is_favourite: boolean }>(`/api/favourites/${destinationId}`, {
      method: 'POST',
    }),

  removeFavourite: (destinationId: number) =>
    apiRequest<{ is_favourite: boolean }>(`/api/favourites/${destinationId}`, {
      method: 'DELETE',
    }),

  // AI Guide & Trip Planner
  getAiStatus: () => apiRequest<AIStatus>('/api/ai/status'),

  chatWithAi: (payload: {
    message: string;
    session_id?: number | null;
    destination_id?: number | null;
    language?: string;
  }) =>
    apiRequest<ChatReplyResponse>('/api/ai/chat', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  listChatSessions: () => apiRequest<ChatSession[]>('/api/ai/sessions'),

  getChatSession: (sessionId: number) =>
    apiRequest<ChatSession>(`/api/ai/sessions/${sessionId}`),

  generateItinerary: (payload: {
    destination: string;
    destination_id?: number | null;
    travel_date?: string;
    num_days: number;
    available_hours: number;
    budget: string;
    num_travellers: number;
    interests: string[];
    travel_pace: string;
    save_itinerary?: boolean;
  }) =>
    apiRequest<Itinerary>('/api/ai/itinerary', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  listItineraries: () => apiRequest<Itinerary[]>('/api/ai/itineraries'),

  deleteItinerary: (id: number) =>
    apiRequest<{ message: string }>(`/api/ai/itineraries/${id}`, { method: 'DELETE' }),

  // Maps
  getMapLocations: (params?: { search?: string; category?: string; state?: string }) => {
    const qs = new URLSearchParams();
    if (params?.search) qs.set('search', params.search);
    if (params?.category && params.category !== 'all') qs.set('category', params.category);
    if (params?.state && params.state !== 'all') qs.set('state', params.state);
    const q = qs.toString();
    return apiRequest<{ locations: MapLocation[] }>(`/api/maps/locations${q ? `?${q}` : ''}`);
  },

  getNearbyLocations: (lat: number, lon: number, radiusKm = 600) =>
    apiRequest<{ nearby: NearbyMapLocation[] }>(
      `/api/maps/nearby?lat=${lat}&lon=${lon}&radius_km=${radiusKm}`
    ),

  // Culture
  listCulture: (params?: { category?: string; search?: string }) => {
    const qs = new URLSearchParams();
    if (params?.category && params.category !== 'all') qs.set('category', params.category);
    if (params?.search) qs.set('search', params.search);
    const q = qs.toString();
    return apiRequest<{ items: CulturalArticle[]; categories: string[] }>(
      `/api/culture${q ? `?${q}` : ''}`
    );
  },

  getCultureArticle: (identifier: string | number) =>
    apiRequest<CulturalArticle>(`/api/culture/${identifier}`),

  // Quizzes
  listQuizzes: (difficulty?: string) => {
    const q = difficulty && difficulty !== 'all' ? `?difficulty=${difficulty}` : '';
    return apiRequest<QuizSummary[]>(`/api/quizzes${q}`);
  },

  getQuiz: (id: number) => apiRequest<QuizDetail>(`/api/quizzes/${id}`),

  submitQuiz: (id: number, answers: Record<number, number>) =>
    apiRequest<QuizSubmitResponse>(`/api/quizzes/${id}/submit`, {
      method: 'POST',
      body: JSON.stringify({ answers }),
    }),

  generateQuiz: (payload: {
    destination_id?: number | null;
    topic: string;
    difficulty: string;
    num_questions: number;
  }) =>
    apiRequest<QuizDetail>('/api/quizzes/generate', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  // Admin
  getAdminStats: () => apiRequest<AdminStats>('/api/admin/stats'),

  createDestination: (payload: Record<string, unknown>) =>
    apiRequest<DestinationDetail>('/api/admin/destinations', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  updateDestination: (id: number, payload: Record<string, unknown>) =>
    apiRequest<DestinationDetail>(`/api/admin/destinations/${id}`, {
      method: 'PUT',
      body: JSON.stringify(payload),
    }),

  deleteDestination: (id: number) =>
    apiRequest<{ message: string }>(`/api/admin/destinations/${id}`, {
      method: 'DELETE',
    }),

  createCultureArticle: (payload: Record<string, unknown>) =>
    apiRequest<CulturalArticle>('/api/admin/culture', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  deleteCultureArticle: (id: number) =>
    apiRequest<{ message: string }>(`/api/admin/culture/${id}`, {
      method: 'DELETE',
    }),

  listKnowledgeDocs: () => apiRequest<KnowledgeDocument[]>('/api/admin/knowledge'),

  addKnowledgeDoc: (payload: {
    title: string;
    source_name: string;
    source_url?: string;
    destination_id?: number | null;
    content: string;
  }) =>
    apiRequest<KnowledgeDocument>('/api/admin/knowledge', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  uploadKnowledgeFile: (formData: FormData) =>
    apiRequest<KnowledgeDocument>('/api/admin/knowledge/upload', {
      method: 'POST',
      body: formData,
    }),

  deleteKnowledgeDoc: (id: number) =>
    apiRequest<{ message: string }>(`/api/admin/knowledge/${id}`, { method: 'DELETE' }),
};
