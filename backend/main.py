from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
import json
import time
from datetime import datetime
from typing import List, Optional

from database import engine, Base, get_db
import models
from core.ai_engine import BehaviorEngine

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="MelloMind API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Helper to ensure default data
def ensure_default_data(db: Session):
    # Ensure default user
    user = db.query(models.User).filter(models.User.username == "parent").first()
    if not user:
        user = models.User(username="parent", parent_pin="1234")
        db.add(user)
        db.commit()
        db.refresh(user)
    
    # Ensure at least one child profile
    child = db.query(models.ChildProfile).filter(models.ChildProfile.user_id == user.id).first()
    if not child:
        child = models.ChildProfile(
            user_id=user.id,
            name="Tiny Explorer",
            age=2,
            avatar="🐼"
        )
        db.add(child)
        db.commit()
        db.refresh(child)
    return user, child

class ConnectionManager:
    def __init__(self):
        self.active_connections: dict[WebSocket, BehaviorEngine] = {}

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections[websocket] = BehaviorEngine()

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            del self.active_connections[websocket]

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            await connection.send_text(message)

manager = ConnectionManager()

@app.get("/")
def read_root(db: Session = Depends(get_db)):
    ensure_default_data(db)
    return {"message": "Welcome to MelloMind API"}

@app.websocket("/ws/playground")
async def websocket_endpoint(
    websocket: WebSocket, 
    child_id: Optional[int] = Query(None),
    db: Session = Depends(get_db)
):
    try:
        await manager.connect(websocket)
        engine = manager.active_connections[websocket]
        
        # Use provided child_id or default to the first one
        if not child_id:
            try:
                _, child = ensure_default_data(db)
                child_id = child.id
            except Exception as e:
                print(f"ERROR: Failed to ensure default data: {e}")
                await websocket.close(code=1011)
                return
        
        try:
            db_session = models.Session(child_profile_id=child_id)
            db.add(db_session)
            db.commit()
            db.refresh(db_session)
        except Exception as e:
            print(f"ERROR: Failed to create session: {e}")
            await websocket.close(code=1011)
            return
        
        print(f"✅ WebSocket session started for child {child_id}")
        
        while True:
            try:
                data = await websocket.receive_text()
                interaction_data = json.loads(data)
                
                # Add to AI engine
                engine.add_interaction(interaction_data)
                
                # Save to database
                db_interaction = models.Interaction(
                    session_id=db_session.id,
                    type=interaction_data.get('type'),
                    sub_type=interaction_data.get('sub_type'),
                    category=interaction_data.get('category'),
                    value=interaction_data.get('value'),
                    x=interaction_data.get('x'),
                    y=interaction_data.get('y')
                )
                
                # Track world change in session if provided
                if interaction_data.get('world'):
                    db_session.world = interaction_data.get('world')
                    
                db.add(db_interaction)
                db.commit()
                
                # Get adaptive feedback
                metrics = engine.get_metrics()
                action = engine.get_adaptive_action()
                
                response = {
                    "type": "adaptive_feedback",
                    "metrics": metrics,
                    "action": action
                }
                await websocket.send_text(json.dumps(response))
            except json.JSONDecodeError:
                print("WARNING: Received invalid JSON")
                continue
            except Exception as e:
                print(f"ERROR in loop: {e}")
                break
                
    except WebSocketDisconnect:
        print("ℹ️ WebSocket disconnected")
        if 'db_session' in locals():
            db_session.end_time = datetime.now()
            db_session.duration = (datetime.now() - db_session.start_time).total_seconds()
            db.commit()
        manager.disconnect(websocket)
    except Exception as e:
        print(f"FATAL WebSocket Error: {e}")
        manager.disconnect(websocket)

# --- CHILD PROFILE ENDPOINTS ---

@app.get("/api/profiles")
def get_profiles(db: Session = Depends(get_db)):
    return db.query(models.ChildProfile).all()

@app.post("/api/profiles")
async def create_profile(profile_data: dict, db: Session = Depends(get_db)):
    user, _ = ensure_default_data(db)
    new_profile = models.ChildProfile(
        user_id=user.id,
        name=profile_data.get('name'),
        age=profile_data.get('age'),
        avatar=profile_data.get('avatar', "🐼")
    )
    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)
    return new_profile

@app.get("/api/profiles/{profile_id}/settings")
def get_profile_settings(profile_id: int, db: Session = Depends(get_db)):
    profile = db.query(models.ChildProfile).filter(models.ChildProfile.id == profile_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return {
        "sound_enabled": profile.sound_enabled,
        "motion_level": profile.motion_level,
        "daily_limit_minutes": profile.daily_limit_minutes,
        "allowed_worlds": profile.allowed_worlds,
        "calm_ending_mode": profile.calm_ending_mode
    }

@app.put("/api/profiles/{profile_id}/settings")
async def update_profile_settings(profile_id: int, settings: dict, db: Session = Depends(get_db)):
    profile = db.query(models.ChildProfile).filter(models.ChildProfile.id == profile_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    for key, value in settings.items():
        if hasattr(profile, key):
            setattr(profile, key, value)
            
    db.commit()
    return {"status": "success"}

# --- DASHBOARD & ANALYTICS ---

@app.get("/api/dashboard/stats")
def get_dashboard_stats(child_id: Optional[int] = None, db: Session = Depends(get_db)):
    query = db.query(models.Session)
    interaction_query = db.query(models.Interaction)
    
    if child_id:
        query = query.filter(models.Session.child_profile_id == child_id)
        interaction_query = interaction_query.join(models.Session).filter(models.Session.child_profile_id == child_id)
        
    total_sessions = query.count()
    total_interactions = interaction_query.count()
    
    # World Usage
    world_counts = db.query(
        models.Session.world, 
        func.count(models.Session.id)
    ).group_by(models.Session.world).all()
    
    # Category breakdown
    category_counts = db.query(
        models.Interaction.category,
        func.count(models.Interaction.id)
    ).filter(models.Interaction.category.isnot(None)).group_by(models.Interaction.category).all()
    
    # Recent sessions
    recent_sessions = query.order_by(models.Session.start_time.desc()).limit(10).all()
    
    # Calculate Personality Profile
    recent_ints = interaction_query.order_by(models.Interaction.timestamp.desc()).limit(200).all()
    temp_engine = BehaviorEngine()
    for item in recent_ints:
        temp_engine.add_interaction({
            "type": item.type,
            "category": item.category,
            "value": item.value
        })
    
    return {
        "total_sessions": total_sessions,
        "total_interactions": total_interactions,
        "world_usage": {w: c for w, c in world_counts},
        "categories": {cat: c for cat, c in category_counts},
        "personality": temp_engine.get_personality_profile(),
        "recent_sessions": [
            {
                "id": s.id,
                "world": s.world,
                "start_time": s.start_time,
                "duration": s.duration
            } for s in recent_sessions
        ]
    }

@app.get("/api/dashboard/heatmap")
def get_dashboard_heatmap(child_id: Optional[int] = None, db: Session = Depends(get_db)):
    query = db.query(models.Interaction.x, models.Interaction.y).filter(
        models.Interaction.x.isnot(None), 
        models.Interaction.y.isnot(None)
    )
    if child_id:
        query = query.join(models.Session).filter(models.Session.child_profile_id == child_id)
        
    coords = query.order_by(models.Interaction.timestamp.desc()).limit(1000).all()
    return [{"x": c.x, "y": c.y} for c in coords]

@app.get("/api/reports/{session_id}")
def get_session_report(session_id: int, db: Session = Depends(get_db)):
    session = db.query(models.Session).filter(models.Session.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    interactions = db.query(models.Interaction).filter(models.Interaction.session_id == session_id).all()
    
    # Basic analysis for the report
    types = [i.type for i in interactions]
    fav_type = max(set(types), key=types.count) if types else "none"
    
    return {
        "session_id": session.id,
        "start_time": session.start_time,
        "duration": session.duration,
        "total_interactions": len(interactions),
        "favorite_interaction": fav_type,
        "chaos_level": "High" if len(interactions) > 100 else "Gentle"
    }
