# Heritage Guide — AI-Powered Heritage Tourism Platform

Heritage Guide is a full-stack, AI-powered heritage tourism web application designed for tourists, students, researchers, and history enthusiasts to explore Indian monuments, architectural traditions, cultural stories, interactive maps, personalized trip itineraries, audio narrations, and educational quizzes.

---

## Core Capabilities

- **22+ Verified Indian Heritage Destinations**: Covers Karnataka landmarks (Hampi, Pattadakal, Badami Cave Temples, Aihole, Mysore Palace, Belur, Halebidu, Western Ghats) and pan-Indian monuments (Taj Mahal, Red Fort, Qutub Minar, Ajanta, Ellora, Konark, Khajuraho, Sanchi, Fatehpur Sikri, Amer Fort, Charminar, Mahabalipuram, Gateway of India, Brihadeeswarar, Rani ki Vav, Varanasi Ghats, National Museum, Salar Jung Museum, Kaziranga).
- **AI Heritage Guide (Gemini + RAG)**: Multi-turn conversational AI historian grounded in a modular vector store (`KnowledgeDocument` + `KnowledgeChunk`) with verifiable source citations, suggested follow-up prompts, voice input (`SpeechRecognition`), multilingual responses (English, Hindi, Kannada, Tamil, Telugu, Marathi, Bengali), and transparent **Verified Knowledge Demo Mode** when `GEMINI_API_KEY` is omitted.
- **AI Trip Planner**: Generates day-wise itineraries customized by destination, days, daily hours, budget, travellers, travel pace, and cultural interests, with account persistence.
- **Interactive Heritage Map**: Powered by Leaflet & OpenStreetMap with marker filtering, nearby attraction discovery, browser Geolocation support, and external navigation links.
- **Audio Heritage Experience**: Browser `SpeechSynthesis` narration with play/pause/stop, speaking speed (`0.85x`–`1.5x`), and language selection.
- **Cultural Discovery & Heritage Quizzes**: Curated articles linked to monuments, plus multi-difficulty quizzes with instant explanations, score tracking, and AI-generated quizzes.
- **Authentication, Personal Dashboard & Admin Console**: JWT authentication with bcrypt password hashing, user favourites, recently explored history, saved itineraries, quiz scores, and role-protected admin curation + `.txt`/`.md` RAG document ingestion.

---

## Tech Stack

- **Frontend**: React 18, TypeScript, Vite, Tailwind CSS v4, Framer Motion, Lucide React, React Router v7, Leaflet
- **Backend**: Python 3.14, FastAPI, Pydantic v2, SQLAlchemy ORM, PyJWT, bcrypt, `google-genai`
- **Database**: SQLite by default (`data/heritage_guide.db`), designed cleanly for seamless migration to PostgreSQL via `DATABASE_URL`

---

## Setup Instructions

### 1. Environment Configuration

Copy `.env.example` to `.env` in the project root (or `backend/.env`):

```bash
cp .env.example .env
```

Set `GEMINI_API_KEY` if you want live Google Gemini AI responses and Gemini embeddings. If left blank, the application runs transparently in **Verified Knowledge Demo Mode** using preloaded destination records and local vector retrieval.

### 2. Backend Setup (FastAPI)

```bash
cd backend
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Interactive Swagger API documentation is available at:
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

### 3. Frontend Setup (React + Vite)

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173` in your browser. Vite automatically proxies `/api/*` requests to `http://127.0.0.1:8000`.

---

## Default Evaluation Accounts

| Role | Email | Password |
| :--- | :--- | :--- |
| Explorer (User) | `explorer@heritageguide.in` | `Heritage@123` |
| Curator (Admin) | `admin@heritageguide.in` | `Admin@Heritage123` |

*(Change admin credentials in `.env` before deploying to production.)*

---

## Running Automated Tests

### Backend API Integration Tests

```bash
cd backend
.\.venv\Scripts\python.exe -m pytest -v
```

### Frontend TypeScript & Production Build

```bash
cd frontend
npm run build
```

---

## Public Deployment (One-Click Unified Deploy on Render)

Because the FastAPI backend serves the compiled React SPA (`frontend/dist`) and `/api/*` from the same origin via the multi-stage [Dockerfile](Dockerfile), you can deploy **both frontend + backend + PostgreSQL** in **one deploy**:

1. On [render.com](https://render.com), click **New + → Blueprint** and select `deelip521/Ai-heritage-Tour-guide-App`.
2. Render automatically reads [render.yaml](render.yaml) to provision both `heritage-guide-db` (PostgreSQL) and `heritage-guide` (Docker web service).
3. Fill in `GEMINI_API_KEY` (optional—leave blank for Demo Mode) and `ADMIN_PASSWORD`, then click **Apply**.

*(Alternatively, you can still deploy `frontend/` separately on Vercel using [frontend/vercel.json](frontend/vercel.json) with `VITE_API_URL` pointing to your backend.)*


