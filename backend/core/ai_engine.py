import time
from typing import List, Dict, Any, Optional
from collections import Counter

# Semantic categories for interaction values
CATEGORIES = {
    'animals': ['🐶', '🐱', '🐘', '🦁', '🐻', '🐒', '🐸', '🐰', '🐼', '🐠', '🐬'],
    'fruits': ['🍎', '🍌', '🍇', '🍓', '🍉', '🍊', '🍒', '🍕', '🥕'],
    'candy': ['🍬', '🍭', '🍫', '🍩', '🍦', '🧁'],
    'space': ['⭐', '🌙', '🚀', '☄️', '🪐', '👽', '☁️'],
    'nature': ['🌸', '🍃', '☀️', '🌈', '🌊', '🎈', '🎁'],
    'music': ['🎵', '🎹', '🥁', '🎺', '🎸']
}

class BehaviorEngine:
    def __init__(self):
        self.interactions: List[Dict[str, Any]] = []
        self.start_time = time.time()
        self.last_interaction_time = time.time()
        self.category_counts = Counter()
        self.world_usage = Counter()
        self.current_world = "fruit"
        
        # Emotional Metrics
        self.intensity = 0.0
        self.chaos = 0.0
        self.emotion = "happy"
        
    def add_interaction(self, interaction: Dict[str, Any]):
        now = time.time()
        interaction['timestamp'] = now
        self.interactions.append(interaction)
        
        # Keep only last 100 interactions for analysis
        if len(self.interactions) > 100:
            self.interactions.pop(0)
            
        self.last_interaction_time = now
        
        # Track world
        world = interaction.get('world', self.current_world)
        self.current_world = world
        self.world_usage[world] += 1
        
        # Track categories
        val = interaction.get('value')
        if val:
            for category, items in CATEGORIES.items():
                if val in items:
                    self.category_counts[category] += 1
                    break
                    
        self.update_emotional_state()

    def update_emotional_state(self):
        if not self.interactions:
            return

        now = time.time()
        recent = [i for i in self.interactions if now - i['timestamp'] < 5]
        density = len(recent) / 5.0 # interactions per second
        
        self.intensity = min(1.0, density / 10.0) # Normalized intensity
        
        # Calculate chaos (randomness of inputs)
        if len(recent) > 5:
            values = [i.get("value", "") for i in recent]
            unique_ratio = len(set(values)) / len(values)
            self.chaos = unique_ratio
        
        # Determine Emotional State
        if self.intensity > 0.8:
            self.emotion = "excited"
        elif self.intensity > 0.5 and self.chaos > 0.7:
            self.emotion = "surprised"
        elif self.intensity < 0.1:
            self.emotion = "sleepy"
        else:
            self.emotion = "happy"
            
        # Overstimulation Detection
        if self.intensity > 0.9 and len(recent) > 25:
            self.emotion = "overwhelmed"

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "intensity": round(self.intensity, 2),
            "chaos": round(self.chaos, 2),
            "emotion": self.emotion,
            "engagement": round(self.intensity, 2), # Legacy support
            "energy": round(self.intensity, 2), # Legacy support
            "curiosity": round(self.chaos, 2) # Legacy support
        }
    
    def get_adaptive_action(self) -> Dict[str, Any]:
        metrics = self.get_metrics()
        idle_time = time.time() - self.last_interaction_time
        
        if self.emotion == "overwhelmed":
            return {"type": "suggest_world", "value": "clouds", "reason": "overstimulation"}
            
        if self.emotion == "sleepy":
            return {"type": "mascot_nudge", "value": "wake_up"}
            
        if self.intensity > 0.7:
            return {"type": "trigger_surprise", "value": "rainbow_storm"}
            
        if idle_time > 20:
            return {"type": "mascot_prompt", "trigger": "idle", "mood": "sleepy"}
            
        return {"type": "continue", "mood": self.emotion}
        
    def get_personality_profile(self) -> Dict[str, str]:
        if not self.category_counts:
            return {"title": "The Joyful Explorer", "description": "Loves trying a bit of everything!"}
            
        top_cat = self.category_counts.most_common(1)[0][0]
        
        profiles = {
            "animals": {"title": "The Animal Whisperer", "description": "Loves finding every furry friend in the garden!"},
            "fruits": {"title": "The Fruit Forager", "description": "Always looking for the brightest, sweetest snacks."},
            "candy": {"title": "The Sweet Tooth", "description": "Drawn to the most colorful and sugary surprises."},
            "space": {"title": "The Cosmic Voyager", "description": "Fascinated by the stars and the glowing moon."},
            "nature": {"title": "The Nature Guardian", "description": "Enjoys peaceful ripples and growing flowers."},
            "music": {"title": "The Tiny Maestro", "description": "A natural sense of rhythm and love for musical notes."}
        }
        
        return profiles.get(top_cat, {"title": "The Joyful Explorer", "description": "Loves trying a bit of everything!"})

