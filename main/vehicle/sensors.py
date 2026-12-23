
import pygame
import math


class VehicleSensors:

    def __init__(self):
        self.sensor_angles = [-90, -60, -30, 0, 30, 60, 90]

        self.max_distance = 150
        self.step_size = 2

        self.readings = []
        self.endpoints = []

    def update(self, car, track_mask):

        self.readings = []
        self.endpoints = []

        origin = pygame.Vector2(car.position.x, car.position.y)

        for relative_angle in self.sensor_angles:

            angle = car.angle + relative_angle
            radians = math.radians(angle)

            direction = pygame.Vector2(math.sin(radians), -math.cos(radians))

            distance = self.cast_ray(origin, direction, track_mask)

            # Normalise reading between 0 and 1.
            normalised_distance = distance / self.max_distance

            self.readings.append(normalised_distance)

            endpoint = origin + direction * distance

            self.endpoints.append(endpoint)

    def cast_ray(self, origin, direction, track_mask):

        distance = 0

        while distance < self.max_distance:

            position = origin + direction * distance

            x = round(position.x)
            y = round(position.y)

            # screen boundaries.
            if (x < 0 or x >= track_mask.get_size()[0] or y < 0 or y >= track_mask.get_size()[1]):
                return distance

            if track_mask.get_at((x, y)) == 0:
                return distance

            distance += self.step_size

        return self.max_distance

    def draw(self, screen, car):

        origin = (round(car.position.x), round(car.position.y))

        for reading, endpoint in zip(self.readings, self.endpoints):

            end = (round(endpoint.x), round(endpoint.y))

            if reading > 0.5:
                colour = (50, 255, 100)
            else:
                colour = (255, 80, 80)

            pygame.draw.line(screen, colour, origin, end, 2)

            pygame.draw.circle(screen, colour, end, 4)
