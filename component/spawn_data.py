import random

class SpawnData:
    def __init__(self):
        # chỉ quan tâm tọa độ y
        self.spawn_points = [
            (0, 301),
            (0, 342),
            (0, 615),
            (0, 626),
        ]

    def spawn_point(self):
        return random.choice(self.spawn_points)
