# MelloMind – Play & Grow
## Step-by-Step Implementation Plan

This document outlines the detailed step-by-step plan to build **MelloMind**, an AI Digital Brain Playground for Little Fingers.

### Phase 1: Project Initialization & Architecture Setup
1. **Initialize Monorepo Structure**
   - Create root directory structure (`frontend/` and `backend/`).
   - Initialize Git repository and `.gitignore`.
2. **Setup Backend (FastAPI)**
   - Initialize Python virtual environment.
   - Install dependencies (`fastapi`, `uvicorn`, `websockets`, `sqlalchemy`, `psycopg2-binary`, etc.).
   - Setup basic FastAPI app in `backend/main.py`.
3. **Setup Frontend (Next.js 14)**
   - Run `npx create-next-app@latest frontend` with TypeScript, Tailwind CSS, and App Router.
   - Install Framer Motion, Recharts, and WebSocket libraries.

### Phase 2: Database & Models (Backend)
1. **Configure PostgreSQL / SQLite**
   - Setup database connection string and session maker.
2. **Define Database Schemas (SQLAlchemy)**
   - `User` model (Parents)
   - `Session` model (Play sessions tracking duration and metrics)
   - `Interaction` model (Individual keypresses, clicks, coordinates)
   - `Insight` model (AI-generated engagement summaries)
   - `Report` model (Shareable Smash Reports)
   - `Settings` model (Parent panel preferences)
3. **Create Database Migrations**
   - Initialize Alembic for schema migrations (optional but recommended for production).

### Phase 3: Core API & WebSockets (Backend)
1. **REST API Endpoints**
   - `GET /api/dashboard/stats`: Fetch parent dashboard metrics.
   - `GET /api/reports/{id}`: Fetch smash report data.
   - `POST /api/settings`: Update parent preferences.
2. **WebSocket Implementation**
   - Create `ws://localhost:8000/ws/playground` endpoint.
   - Handle incoming interaction events (keys, clicks, touch).
3. **AI Behavior Engine Logic**
   - Implement real-time tracking for idle time, interaction speed, randomness, and engagement.
   - Create rules (e.g., repeating keys -> new shapes; idle -> mascot prompt).
   - Send adaptive responses back to the client via WebSockets.

### Phase 4: Fullscreen Playground (Frontend)
1. **Playground UI & Layout**
   - Implement fullscreen container with soft pastel background.
   - Add "Hold to open Parent Panel" logic in the top-left corner.
2. **Mascot Component**
   - Create a central SVG/animated mascot.
   - Implement basic reactions (happy, sleeping, surprised) using Framer Motion.
3. **Interactive Effects (Keyboard & Touch)**
   - Listen for `keydown`, `click`, `touchstart`, and `touchmove` events.
   - Trigger visual effects (Sparkles, Confetti, Bubbles) at coordinates.
   - Implement sound effect triggers per interaction.
4. **WebSocket Integration**
   - Connect Next.js to the FastAPI WebSocket.
   - Stream interactions to the backend and apply incoming adaptive AI state changes.

### Phase 5: Play Modes & Themes (Frontend)
1. **Theme Switcher**
   - Implement distinct themes: Space, Underwater, Calm Garden, Rainbow Rain, etc.
2. **Mode Specific Animations**
   - E.g., Music Keys mapping to notes, Animal Friends generating animal emojis.

### Phase 6: Parent Panel & Dashboard (Frontend)
1. **Parent Panel Overlay**
   - Create secure overlay with toggles: Sound, Theme, Motion Level.
2. **Smash Report Page**
   - Display a beautifully formatted "Report Card" showing chaos level, favorite mode, etc.
3. **Parent Dashboard**
   - Integrate Recharts to visualize interaction trends over time (attention, curiosity).
   - Display AI-generated insights from the backend.

### Phase 7: Deployment & DevOps
1. **Dockerization**
   - Write `Dockerfile` for the Next.js frontend.
   - Write `Dockerfile` for the FastAPI backend.
   - Create `docker-compose.yml` to orchestrate Frontend, Backend, and PostgreSQL.
2. **GitHub Actions (CI/CD)**
   - Write workflow file `.github/workflows/main.yml` to run tests and build Docker images on push.
3. **Documentation**
   - Write detailed `README.md` with setup instructions and architecture explanation.

### Phase 8: Final Polish & Review
- Test mobile and tablet responsiveness.
- Verify sound latency and animation frame rates.
- Ensure the application safely handles rapid, chaotic inputs (toddler-safe).
