
import pygame
import math
from pathlib import Path
from PIL import Image


class Car:

    def __init__(self, x, y):

        self.position = pygame.Vector2(x, y)

        self.angle = 0.0

        self.speed = 0.0
        self.max_speed = 300.0
        self.max_reverse_speed = 60.0

        self.acceleration = 180.0
        self.braking = 300.0
        self.friction = 80.0

        self.steering_speed = 150.0

        # Off-track physics
        self.off_track_max_speed = 140.0
        self.off_track_acceleration = 90.0
        self.off_track_braking = 180.0
        self.off_track_friction = 160.0
        self.off_track_steering = 75.0

        self.on_track = True

        image_path = (Path(__file__).parent / "assets" / "car_image.png")

        pil_image = Image.open(image_path).convert("RGBA")

        image_data = pil_image.tobytes()

        original_image = pygame.image.fromstring(image_data, pil_image.size, "RGBA").convert_alpha()

        self.image = pygame.transform.smoothscale(original_image, (15, 33))

    def update(self, keys, dt, on_track):

        self.on_track = on_track

        if self.on_track:
            max_speed = self.max_speed
            acceleration = self.acceleration
            braking = self.braking
            friction = self.friction
            steering_speed = self.steering_speed

        else:
            max_speed = self.off_track_max_speed
            acceleration = self.off_track_acceleration
            braking = self.off_track_braking
            friction = self.off_track_friction
            steering_speed = self.off_track_steering

        if keys[pygame.K_w]:
            self.speed += acceleration * dt

        elif keys[pygame.K_s]:
            self.speed -= braking * dt

        if self.speed > 0:
            self.speed = max(0, self.speed - friction * dt)

        elif self.speed < 0:
            self.speed = min(0, self.speed + friction * dt)


        if self.on_track:
            self.speed = max(-self.max_reverse_speed, min(self.speed, self.max_speed))
        else:
            self.speed = max(-self.max_reverse_speed, min(self.speed, self.off_track_max_speed))

        steering = 0

        if keys[pygame.K_a]:
            steering = -1

        if keys[pygame.K_d]:
            steering = 1

        # Steering becomes stronger as the car moves.
        speed_factor = min(abs(self.speed) / 100, 1.0)

        #when reversing
        reverse_factor = 1 if self.speed >= 0 else -1

        self.angle += (steering * steering_speed * speed_factor * reverse_factor * dt)

        radians = math.radians(self.angle)

        direction = pygame.Vector2(math.sin(radians), -math.cos(radians))

        self.position += direction * self.speed * dt

    @property
    def x(self):
        return self.position.x

    @property
    def y(self):
        return self.position.y
