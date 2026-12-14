export interface User {
  id: number;
  name: string;
  email: string;
  role: 'user' | 'admin';
  preferred_language: string;
  interests: string[];
  bio?: string | null;
  created_at: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
  user: User;
}

export interface DestinationSummary {
  id: number;
  slug: string;
  name: string;
  country: string;
  state: string;
  city: string;
  latitude: number;
  longitude: number;
  category: string;
  historical_period: string;
  unesco_status?: string | null;
  short_description: string;
  suggested_duration_hours: number;
  image_url: string;
  is_featured: boolean;
  popularity_score: number;
  is_favourite: boolean;
}

export interface DestinationImage {
  id?: number;
  image_url: string;
  caption: string;
  attribution: string;
  display_order: number;
}

export interface TimelineEvent {
  year: string;
  event: string;
}

export interface NearbyAttraction {
  name: string;
  distance_km: number;
  description: string;
}

export interface SourceReference {
  title: string;
  publisher?: string;
  source_name?: string;
  url?: string;
  source_url?: string;
  excerpt?: string;
}

export interface DestinationDetail extends DestinationSummary {
  detailed_history: string;
  architecture: string;
  cultural_significance: string;
  interesting_facts: string[];
  historical_timeline: TimelineEvent[];
  important_events: string[];
  visitor_info: Record<string, string>;
  nearby_attractions: NearbyAttraction[];
  sources: SourceReference[];
  images: DestinationImage[];
  created_at: string;
  updated_at: string;
}

export interface DestinationListResponse {
  items: DestinationSummary[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
  categories: string[];
  states: string[];
}

export interface ChatMessage {
  id: number;
  role: 'user' | 'assistant';
  content: string;
  references: SourceReference[];
  mode: string;
  created_at: string;
}

export interface ChatSession {
  id: number;
  title: string;
  destination_id?: number | null;
  language: string;
  created_at: string;
  updated_at: string;
  messages: ChatMessage[];
}

export interface ChatReplyResponse {
  session_id: number;
  reply: ChatMessage;
  mode: string;
  gemini_configured: boolean;
  setup_notice?: string | null;
  suggested_questions: string[];
  references: SourceReference[];
}

export interface AIStatus {
  gemini_configured: boolean;
  model: string;
  setup_notice?: string | null;
  supported_languages: string[];
}

export interface ItineraryStop {
  id?: number;
  day_number: number;
  stop_order: number;
  title: string;
  description: string;
  destination_id?: number | null;
  duration_hours: number;
  travel_distance_km?: number | null;
  time_slot: string;
  tips: string;
}

export interface Itinerary {
  id?: number;
  title: string;
  destination_name: string;
  destination_id?: number | null;
  travel_date?: string | null;
  num_days: number;
  available_hours_per_day: number;
  budget: string;
  num_travellers: number;
  interests: string[];
  travel_pace: string;
  overview: string;
  practical_tips: string[];
  estimated_budget_breakdown: string;
  mode: string;
  gemini_configured?: boolean;
  setup_notice?: string | null;
  stops: ItineraryStop[];
  created_at?: string;
}

export interface MapLocation {
  id: number;
  slug: string;
  name: string;
  city: string;
  state: string;
  country: string;
  category: string;
  historical_period: string;
  unesco_status?: string | null;
  latitude: number;
  longitude: number;
  short_description: string;
  image_url: string;
  nearby_attractions: NearbyAttraction[];
  google_maps_url: string;
  osm_url: string;
}

export interface NearbyMapLocation {
  id: number;
  slug: string;
  name: string;
  city: string;
  state: string;
  category: string;
  latitude: number;
  longitude: number;
  distance_km: number;
  image_url: string;
  short_description: string;
  google_maps_url: string;
}

export interface CulturalArticle {
  id: number;
  slug: string;
  title: string;
  category: string;
  region: string;
  summary: string;
  content: string;
  image_url: string;
  related_destination_ids: number[];
  related_destinations?: {
    id: number;
    slug: string;
    name: string;
    city: string;
    state: string;
    image_url: string;
  }[];
  sources: SourceReference[];
  created_at: string;
  updated_at: string;
}

export interface QuizQuestionPublic {
  id: number;
  question_text: string;
  options: string[];
  difficulty: string;
}

export interface QuizSummary {
  id: number;
  title: string;
  description: string;
  category: string;
  difficulty: string;
  destination_id?: number | null;
  is_ai_generated: boolean;
  question_count: number;
  created_at: string;
}

export interface QuizDetail extends QuizSummary {
  questions: QuizQuestionPublic[];
}

export interface QuizAnswerFeedback {
  question_id: number;
  question_text: string;
  selected_option_index?: number | null;
  correct_option_index: number;
  is_correct: boolean;
  explanation: string;
  source_reference: string;
}

export interface QuizSubmitResponse {
  attempt_id?: number | null;
  quiz_id: number;
  quiz_title: string;
  score: number;
  total_questions: number;
  percentage: number;
  feedback: QuizAnswerFeedback[];
}

export interface QuizAttempt {
  id: number;
  quiz_id: number;
  quiz_title: string;
  score: number;
  total_questions: number;
  percentage: number;
  completed_at: string;
}

export interface DashboardData {
  user: User;
  favourites: DestinationSummary[];
  recently_explored: DestinationSummary[];
  saved_itineraries: Itinerary[];
  quiz_scores: QuizAttempt[];
}

export interface KnowledgeDocument {
  id: number;
  title: string;
  destination_id?: number | null;
  source_name: string;
  source_url: string;
  content: string;
  chunk_count: number;
  is_indexed: boolean;
  created_at: string;
  updated_at: string;
}

export interface AdminStats {
  total_users: number;
  total_destinations: number;
  total_cultural_articles: number;
  total_quizzes: number;
  total_quiz_attempts: number;
  total_chat_sessions: number;
  total_itineraries: number;
  total_knowledge_documents: number;
  total_knowledge_chunks: number;
  gemini_configured: boolean;
}
