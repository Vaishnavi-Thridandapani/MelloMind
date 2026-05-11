import time
from typing import List, Dict, Optional

class BehaviorEngine:
    def __init__(self):
        self.interactions: List[Dict] = []
        self.start_time = time.time()
        self.last_interaction_time = time.time()
        
        # State metrics
        self.engagement = 0.5
        self.intensity = 0.0
        self.chaos = 0.0
        self.emotion = "happy"
        
    def add_interaction(self, data: Dict):
        now = time.time()
        data["timestamp"] = now
        self.interactions.append(data)
        
        # Keep only last 50 interactions for real-time analysis
        if len(self.interactions) > 50:
            self.interactions.pop(0)
            
        self.last_interaction_time = now
        self.update_metrics()

    def update_metrics(self):
        if not self.interactions:
            return

        # Calculate interaction density (speed)
        recent = [i for i in self.interactions if time.time() - i["timestamp"] < 5]
        density = len(recent) / 5.0 # interactions per second
        
        self.intensity = min(1.0, density / 10.0) # Normalized intensity
        
        # Calculate chaos (randomness of keys/clicks)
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
        if self.intensity > 0.9 and len(recent) > 20:
            self.emotion = "overwhelmed"

    def get_metrics(self) -> Dict:
        return {
            "engagement": self.intensity,
            "chaos": self.chaos,
            "emotion": self.emotion,
            "intensity": self.intensity
        }

    def get_adaptive_action(self) -> Dict:
        if self.emotion == "overwhelmed":
            return {"type": "suggest_world", "value": "clouds", "reason": "overstimulation"}
        if self.emotion == "sleepy":
            return {"type": "mascot_nudge", "value": "wake_up"}
        if self.intensity > 0.7:
            return {"type": "trigger_surprise", "value": "rainbow_storm"}
        return {"type": "none"}

    def get_personality_profile(self) -> str:
        if self.chaos > 0.8: return "Rainbow Explorer"
        if self.intensity > 0.7: return "Music Jumper"
        if self.emotion == "sleepy": return "Calm Dreamer"
        return "Curious Scientist"

