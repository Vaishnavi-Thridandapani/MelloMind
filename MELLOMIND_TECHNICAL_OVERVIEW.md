# MelloMind – Technical Overview & File Structure

MelloMind is a full-stack AI-driven interactive playground for toddlers, featuring a real-time behavioral analysis engine and a comprehensive parent dashboard.

## Project Structure

```text
MelloMind/
├── backend/                # FastAPI Python Backend
│   ├── core/               # AI & Behavior Logic
│   │   ├── ai_engine.py       # Main AI processing logic
│   │   └── behavior_engine.py # Real-time interaction tracking
│   ├── main.py             # API entry point & WebSocket handler
│   ├── models.py           # SQLAlchemy database models
│   ├── database.py         # DB connection setup
│   ├── sample_data.py      # Seed data script
│   └── Dockerfile          # Backend container config
├── frontend/               # Next.js 14 Frontend
│   ├── app/                # App Router pages
│   │   ├── layout.tsx      # Root layout (Glassmorphism & Background)
│   │   ├── page.tsx        # Landing Page
│   │   ├── dashboard/      # Parent Dashboard views
│   │   └── playground/     # Interactive Playground route
│   ├── components/         # UI Components
│   │   ├── Dashboard/      # Analytics & Reports components
│   │   ├── Parent/         # Parent Panel & Settings
│   │   ├── Playground/     # World-specific interactive layers
│   │   ├── Mascot.tsx      # Reactive AI Mascot
│   │   └── InteractiveLayer.tsx # Global interaction handler
│   ├── lib/                # Shared utilities
│   ├── hooks/              # Custom React hooks
│   └── Dockerfile          # Frontend container config
├── docker-compose.yml      # Multi-container orchestration
└── PROJECT_DESCRIPTION.md  # High-level product overview
```

---

## Backend Implementation Details (`backend/`)

### 1. `main.py`
The core entry point of the FastAPI application. It handles:
- **WebSockets**: Manages active playground sessions via `/ws/playground`.
- **REST API**: Provides endpoints for fetching dashboard stats, profile settings, and session reports.
- **Data Persistence**: Saves every interaction (key, click, touch) to the database in real-time.
- **Adaptive Feedback**: Coordinates between the `BehaviorEngine` and the frontend to provide real-time AI responses.

### 2. `core/behavior_engine.py`
A stateful engine that tracks:
- **Interaction Metrics**: Speed, repetition, and randomness of inputs.
- **Engagement Scoring**: Calculates "Curiosity", "Attention", and "Energy" based on the last 50 interactions.
- **Adaptive Actions**: Suggests changes (e.g., "switch_to_calm", "trigger_surprise") based on the toddler's behavior.

### 3. `models.py`
Defines the database schema using SQLAlchemy:
- `User`: Parent accounts and authentication.
- `ChildProfile`: Per-child settings (motion level, sound, daily limits).
- `Session`: Tracks individual play sessions and durations.
- `Interaction`: Granular logs of every input event (type, coordinates, value).

---

## Frontend Implementation Details (`frontend/`)

### 1. `app/playground/page.tsx`
The main interactive environment.
- **Fullscreen Experience**: Uses a "Safe Exit" mechanism for toddlers.
- **WebSocket Client**: Streams interaction data to the backend and receives adaptive feedback.
- **Dynamic Themes**: Loads different worlds (Space, Underwater, etc.) based on state.

### 2. `components/Mascot.tsx`
A central, SVG-based animated character that:
- Reacts to inputs with Framer Motion animations.
- Changes "Mood" (Happy, Surprised, Thinking) based on AI feedback from the backend.
- Provides visual cues when the toddler is idle.

### 3. `components/InteractiveLayer.tsx`
The engine behind the visual effects.
- **Event Listeners**: Captures keyboard smashes and screen taps.
- **Particles & Effects**: Spawns bubbles, sparkles, or confetti at interaction points.
- **Sound Engine**: Triggers auditory feedback mapped to the current theme.

### 4. `app/dashboard/`
The parent's analytical view.
- **Recharts Integration**: Visualizes interaction trends (e.g., energy levels over time).
- **Heatmaps**: Shows where on the screen the toddler is interacting most.
- **Smash Reports**: Beautifully formatted summary of the latest play session.

---

## Real-Time Data Flow

1. **Input**: Toddler smashes keys or taps the screen.
2. **Frontend**: `InteractiveLayer` captures the event, renders a visual effect, and sends a JSON payload over WebSocket.
3. **Backend**: `main.py` receives the payload, saves it to the DB, and passes it to `BehaviorEngine`.
4. **AI Processing**: `BehaviorEngine` recalculates engagement scores and determines if an adaptive action is needed.
5. **Response**: Backend sends metrics and suggested actions back to the frontend.
6. **Adaptation**: Frontend updates the Mascot's mood or transitions the theme based on the AI response.

## DevOps & Deployment
- **Docker**: Both frontend and backend are containerized for consistent development and deployment.
- **SQLite**: Used as the default database for easy local setup, easily swappable for PostgreSQL in production.
