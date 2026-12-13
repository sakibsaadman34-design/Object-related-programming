class vehicle:
    def __init__(self, max_speed, mileage):
        self.max_speed = max_speed
        self.mileage = mileage

ModelX = vehicle(244, 18)

print(f"ModelX's max speed is:{ModelX.max_speed:^}")

print(f"ModelX's mileage is:{ModelX.mileage:^}")