import numpy as np
from sklearn.ensemble import IsolationForest
from datetime import datetime

class AnomalyDetector:
    def __init__(self):
        self.model = IsolationForest(
            contamination=0.05,  # expects 5% of data to be anomalies
            random_state=42
        )
        self.trained = False
        self.readings = []        # stores recent readings for training
        self.min_readings = 20    # need at least 20 readings before training

    def add_reading(self, cpu: float, ram: float, disk: float):
        self.readings.append([cpu, ram, disk])

        # keep only last 200 readings
        if len(self.readings) > 200:
            self.readings = self.readings[-200:]

        # retrain every time we get enough data
        if len(self.readings) >= self.min_readings:
            self._train()

    def _train(self):
        X = np.array(self.readings)
        self.model.fit(X)
        self.trained = True

    def is_anomaly(self, cpu: float, ram: float, disk: float) -> bool:
        if not self.trained:
            print(f"  [detector] Not enough data yet ({len(self.readings)}/{self.min_readings} readings)")
            return False

        result = self.model.predict([[cpu, ram, disk]])
        return result[0] == -1   # -1 means anomaly, 1 means normal

    def get_anomaly_score(self, cpu: float, ram: float, disk: float) -> float:
        if not self.trained:
            return 0.0
        score = self.model.score_samples([[cpu, ram, disk]])
        return round(float(score[0]), 4)


# single instance shared across the whole app
detector = AnomalyDetector()