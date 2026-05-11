# MelloMind – Play & Grow
**AI Digital Brain Playground for Little Fingers**

MelloMind is a premium, modern, interactive digital playground designed for toddlers. Every keyboard smash, click, or touch generates magical visual and auditory feedback. The application is powered by an AI-driven adaptive behavior engine that adjusts the themes, animations, and sounds based on the child's interactions, along with a comprehensive Parent Panel and Dashboard.

## Features
- **Fullscreen Playground**: Safe, interactive keyboard-smash area.
- **AI Behavior Engine**: WebSockets track interactions in real-time, adapting themes, sounds, and animations dynamically.
- **Parent Dashboard**: Beautiful data visualization summarizing play sessions, engagement, curiosity, and AI-generated insights.
- **Smash Report**: Shareable report cards for individual play sessions.

## Tech Stack
- **Frontend**: Next.js 14, React, TypeScript, Tailwind CSS, Framer Motion, Recharts
- **Backend**: FastAPI, Python, PostgreSQL/SQLite, WebSockets, SQLAlchemy
- **DevOps**: Docker, Docker Compose, GitHub Actions

## Setup Instructions

### Local Development (Without Docker)

#### 1. Setup Backend
```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
python sample_data.py # Optional: generate sample data
uvicorn main:app --reload --port 8000
```

#### 2. Setup Frontend
```bash
cd frontend
npm install
npm run dev
```

The application will be running at `http://localhost:3000`.

### Using Docker Compose
Ensure Docker Desktop is running.
```bash
docker-compose up --build
```
This will start both the Next.js frontend (port 3000) and the FastAPI backend (port 8000).

## Architecture
- `frontend/` contains the Next.js 14 App Router codebase.
- `backend/` contains the FastAPI application, SQLite database, and WebSocket AI Engine.
- `.github/workflows/` contains CI/CD pipelines.

Enjoy the playground! ✨
