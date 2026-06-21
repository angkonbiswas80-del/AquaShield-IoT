import math
import random

class SalmonFarmSimulator:
    def __init__(self):
        self.time_tick = 0
        self.MIN_TEMP = 8.0
        self.MAX_TEMP = 15.0
        self.MIN_DO = 6.0
        self.MIN_PH = 6.5
        self.MAX_PH = 8.5

    def generate_metrics(self):
        self.time_tick += 1
        
        # Temperature simulation using a sine wave for diurnal cycle
        base_temp = 11.0
        diurnal_variation = 2.5 * math.sin(self.time_tick * 0.1)
        noise = random.uniform(-0.5, 0.5)
        temperature = base_temp + diurnal_variation + noise
        
        # Dissolved Oxygen (DO) simulation with an inverse relation to temperature
        dissolved_oxygen = 8.5 - (temperature * 0.1) + random.uniform(-0.25, 0.25)
        
        # pH simulation
        ph = 7.4 + random.uniform(-0.25, 0.25)
        
        # Force a critical anomaly scenario every 20 ticks
        if self.time_tick % 20 == 0:
            dissolved_oxygen = 4.2
            
        # Edge intelligence rule-based anomaly detection
        is_anomaly = (
            temperature > self.MAX_TEMP or temperature < self.MIN_TEMP or
            dissolved_oxygen < self.MIN_DO or
            ph < self.MIN_PH or ph > self.MAX_PH
        )
        
        return {
            "temperature": round(temperature, 2),
            "ph": round(ph, 2),
            "dissolved_oxygen": round(dissolved_oxygen, 2),
            "is_anomaly": is_anomaly
        }