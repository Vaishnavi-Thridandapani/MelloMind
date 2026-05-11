from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    password_hash = Column(String, nullable=True) # For future auth
    parent_pin = Column(String, default="1234")
    
    child_profiles = relationship("ChildProfile", back_populates="user")

class ChildProfile(Base):
    __tablename__ = "child_profiles"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    name = Column(String, index=True)
    age = Column(Integer, nullable=True)
    avatar = Column(String, nullable=True) # URL to cute mascot/sticker
    
    # Safety & Experience Settings
    sound_enabled = Column(Boolean, default=True)
    motion_level = Column(String, default="high") # low, medium, high
    daily_limit_minutes = Column(Integer, default=30)
    allowed_worlds = Column(JSON, default=lambda: ["Rainbow Smash", "Fruit Pop", "Animal Parade"])
    calm_ending_mode = Column(Boolean, default=False)
    
    user = relationship("User", back_populates="child_profiles")
    sessions = relationship("Session", back_populates="child_profile")
    achievements = relationship("Achievement", back_populates="child_profile")

class Achievement(Base):
    __tablename__ = "achievements"
    id = Column(Integer, primary_key=True, index=True)
    child_profile_id = Column(Integer, ForeignKey("child_profiles.id"))
    title = Column(String) # e.g. "Fruit Explorer", "Music Maker"
    category = Column(String)
    unlocked_at = Column(DateTime(timezone=True), server_default=func.now())
    
    child_profile = relationship("ChildProfile", back_populates="achievements")

class Session(Base):
    __tablename__ = "sessions"
    id = Column(Integer, primary_key=True, index=True)
    child_profile_id = Column(Integer, ForeignKey("child_profiles.id"))
    world = Column(String, default="Rainbow Smash")
    start_time = Column(DateTime(timezone=True), server_default=func.now())
    end_time = Column(DateTime(timezone=True), nullable=True)
    duration = Column(Float, default=0.0) # in seconds
    
    child_profile = relationship("ChildProfile", back_populates="sessions")
    interactions = relationship("Interaction", back_populates="session")

class Interaction(Base):
    __tablename__ = "interactions"
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("sessions.id"))
    type = Column(String) # 'key', 'click', 'touch', 'drag', 'story', 'music'
    sub_type = Column(String, nullable=True) # e.g. 'emoji_burst', 'story_advance', 'note_play'
    category = Column(String, nullable=True) # 'fruit', 'animal', 'candy', etc.
    value = Column(String, nullable=True) # key pressed or emoji used
    x = Column(Float, nullable=True)
    y = Column(Float, nullable=True)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    
    session = relationship("Session", back_populates="interactions")
