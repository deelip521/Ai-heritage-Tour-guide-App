# Heritage Guide REST API Reference

Base URL (Development): `http://127.0.0.1:8000`
Interactive OpenAPI / Swagger UI: `GET /docs`

## Authentication (`/api/auth`)
- `POST /api/auth/register` — Register a user account, returns JWT `access_token` and user profile.
- `POST /api/auth/login` — Authenticate with email/password, returns JWT `access_token`.
- `POST /api/auth/logout` — Stateless logout confirmation.
- `GET /api/auth/me` — Get current authenticated user (`Bearer` token required).

## Users & Dashboard (`/api/users`)
- `GET /api/users/profile` — Fetch user preferences.
- `PUT /api/users/profile` — Update name, preferred language, interests, and bio.
- `GET /api/users/dashboard` — Fetch favourites, recently explored sites, saved itineraries, and quiz scores.

## Heritage Destinations (`/api/destinations`)
- `GET /api/destinations` — Query params: `search`, `category`, `state`, `country`, `featured`, `sort` (`popularity|name|duration|newest`), `page`, `page_size`.
- `GET /api/destinations/{id_or_slug}` — Full destination dossier including timeline, architecture, visitor info, nearby attractions, and verified sources.

## Favourites (`/api/favourites`)
- `GET /api/favourites` — List user's favourite destinations.
- `POST /api/favourites/{destination_id}` — Add destination to favourites.
- `DELETE /api/favourites/{destination_id}` — Remove destination from favourites.

## AI Heritage Guide & Trip Planner (`/api/ai`)
- `GET /api/ai/status` — Reports `gemini_configured`, active model, and supported languages.
- `POST /api/ai/chat` — Conversational AI guide with `session_id`, `destination_id`, `language`, and RAG references.
- `POST /api/ai/ask` — Natural language Q&A endpoint.
- `GET /api/ai/sessions` — List user's saved chat sessions.
- `GET /api/ai/sessions/{session_id}` — Retrieve full session transcript.
- `POST /api/ai/itinerary` — Generate day-wise personalized itinerary (auto-saves for authenticated users).
- `GET /api/ai/itineraries` — List user's saved itineraries.
- `DELETE /api/ai/itineraries/{id}` — Delete a saved itinerary.

## Maps (`/api/maps`)
- `GET /api/maps/locations` — Coordinates and marker summaries for Leaflet rendering.
- `GET /api/maps/nearby?lat=...&lon=...&radius_km=...` — Haversine nearest heritage sites from user geolocation.

## Cultural Discovery (`/api/culture`)
- `GET /api/culture` — Filterable list of cultural heritage articles and categories.
- `GET /api/culture/{id_or_slug}` — Full article content with linked heritage destinations.

## Heritage Quizzes (`/api/quizzes`)
- `GET /api/quizzes` — List quizzes (optional `difficulty` filter).
- `GET /api/quizzes/{id}` — Quiz questions (without revealing answers).
- `POST /api/quizzes/{id}/submit` — Score submission, persist attempt if logged in, return explanations + references.
- `POST /api/quizzes/generate` — Generate a new grounded quiz on a topic or monument.
- `GET /api/quizzes/attempts/me` — User's past quiz scores.

## Admin Console (`/api/admin`, role=`admin` required)
- `GET /api/admin/stats` — Application and RAG chunk statistics.
- `POST /api/admin/destinations` / `PUT` / `DELETE` — Manage heritage destinations (auto-indexes RAG dossier on creation).
- `POST /api/admin/culture` / `PUT` / `DELETE` — Manage cultural discovery articles.
- `GET /api/admin/knowledge` / `POST` / `POST /upload` / `DELETE` — Register or upload `.txt`/`.md` documents into the modular RAG vector store.
- `GET` / `POST` / `DELETE` `/api/admin/quizzes/{id}/questions` — Manage quiz questions.
