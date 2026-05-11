# MelloMind – Play & Grow
**AI Digital Brain Playground for Little Fingers**

## Project Overview
MelloMind is a premium, modern, interactive digital playground designed for toddlers. The application provides a safe, fullscreen keyboard-smash website where children can press keys, touch, click, drag, and explore. Every action generates beautiful animations, sounds, colors, and themes. MelloMind is powered by an AI-driven adaptive behavior engine that adjusts the environment based on the child's interactions, along with a comprehensive Parent Panel and Dashboard.

## Technology Stack
- **Frontend**: Next.js 14, React, TypeScript, Tailwind CSS, Framer Motion, Recharts
- **Backend**: FastAPI, Python, PostgreSQL / SQLite
- **Real-Time Communication**: WebSockets
- **DevOps**: Docker, Docker Compose, GitHub Actions

## Core Pages
1. **Landing Page**: A beautiful, pastel-themed welcome screen inviting parents and toddlers to start playing.
2. **Fullscreen Playground**: The primary interactive area where toddlers smash keys and touch the screen to generate effects.
3. **Parent Panel**: A secure overlay accessible only by holding a specific corner or typing a passcode, allowing settings adjustments.
4. **Smash Report**: A post-session summary report showing chaos levels and favorite play modes.
5. **Parent Dashboard**: An analytics view using charts to display engagement trends and sessions over time.
6. **Insights Page**: AI-generated text insights analyzing the toddler's behavior and learning patterns.
7. **History Page**: A log of previous play sessions and their respective metrics.

## Playground UI & Experience
- **Visuals**: Fullscreen soft pastel background with floating bubbles, stars, animals, moons, and flowers.
- **Centerpiece**: A large, cute, animated mascot in the center that reacts to the child's inputs.
- **Effects**: Sparkle trails for mouse movements, confetti and bubbles for clicks, and dynamic sound effects for key presses.
- **Accessibility**: Includes a "Reduce Motion" mode.

## Play Modes
- Sparkles
- Confetti
- Bubbles
- Space
- Underwater
- Calm Garden
- Music Keys
- Animal Friends
- Rainbow Rain
- Star Galaxy

## AI Behavior Engine
The engine tracks real-time data over WebSockets and adapts the frontend experience accordingly.
### Tracked Metrics:
- Key presses, mouse clicks, and touch taps
- Repeated keys and typing speed
- Idle time and session duration
- Randomness, Curiosity, Attention, and Engagement scores

### Adaptive Rules:
- **Repetition**: If the child repeats the same key, introduce new colors and shapes to encourage exploration.
- **Idle Timeout**: If the child is idle, the mascot gently animates or makes a sound to invite them back.
- **High Energy**: If interaction speed is fast, increase animation intensity and switch to vibrant themes.
- **Calm Down**: If interactions slow down, transition automatically to a calmer mode (e.g., Calm Garden).
- **Curiosity Rewards**: High curiosity scores unlock surprise effects and special sounds.

## Parent Features
### Parent Panel (Settings)
- Sound On/Off toggles
- Theme and Motion Level selectors
- Full Emoji Mode & Per-Key Sound Mode
- Safe exit mechanism for the fullscreen playground

### Parent Dashboard
- Displays total sessions and interactions.
- Visualizes attention, curiosity, and engagement trends via interactive charts (Recharts).
- Provides actionable, AI-generated parent insights based on the child's play data.

## Database Schema (SQLAlchemy)
- **Users**: Parent accounts.
- **Sessions**: Tracks start time, end time, and duration of play sessions.
- **Interactions**: Granular logging of 'key', 'click', or 'touch' events with X/Y coordinates and timestamps.
- **Insights**: Stored AI-generated summaries.
- **Reports**: Data for the shareable Smash Reports.
- **Settings**: Per-user preferences (themes, sound, motion).

## Additional Startup-Level Features

### Child Profile System
MelloMind supports multiple child profiles under one parent account. Each profile stores age group, favorite play mode, preferred theme, sound preference, motion sensitivity, and session history. This makes the experience personalized for every child.

### Smart Parent Onboarding
During first-time setup, parents choose the child’s age range, preferred interaction style, sound level, motion level, and safety preferences. Based on this, MelloMind automatically creates a safe and personalized play environment.

### AI Play Recommendation Engine
After every session, the system recommends the next best play mode. For example, if the child shows high curiosity, it may suggest Star Galaxy or Animal Friends. If engagement drops, it may suggest Music Keys or Bubble Pop.

### Milestone & Badge System
Children unlock cute badges such as First Sparkle, Bubble Explorer, Little Musician, Rainbow Finder, Star Collector, Calm Cloud, and Curious Explorer. These badges make the experience fun while helping parents understand progress.

### Gentle Session Ending
Parents can set daily play limits. When play time is almost over, the app slowly shifts into Calm Garden mode, reduces sounds, shows soft animations, and ends with a positive goodbye message.

### Shareable Smash Report Card
After every play session, MelloMind generates a beautiful shareable report card with total smashes, favorite mode, curiosity score, engagement level, and today’s tiny achievement.

### Offline-First Play
The playground works even without internet. All interactions are stored locally and synced to the backend when the connection is available.

### Privacy & Safety First
MelloMind follows a child-safe design approach:
- no ads
- no public child profiles
- no unnecessary camera access
- parent-controlled data deletion
- local-only mode option
- safe exit system
- reduce motion support

### Preschool / Daycare Mode
A future version can support teachers and daycare centers. Educators can create classroom groups, observe engagement trends, and generate simple developmental reports for each child.

### Monetization Model
MelloMind can use a freemium model:
- Free: basic playground and limited reports
- Premium: advanced parent dashboard, AI insights, multiple profiles
- School Plan: daycare/preschool dashboard
- Enterprise: early learning center analytics
