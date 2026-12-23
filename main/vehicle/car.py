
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

        image_path = (Path(__file__).parent / "assets" / "car_image.png")

        pil_image = Image.open(image_path).convert("RGBA")

        image_data = pil_image.tobytes()

        original_image = pygame.image.fromstring(image_data, pil_image.size, "RGBA").convert_alpha()

        self.image = pygame.transform.smoothscale(original_image, (15, 33))

    def update(self, keys, dt):

        if keys[pygame.K_w]:
            self.speed += self.acceleration * dt

        elif keys[pygame.K_s]:
            self.speed -= self.braking * dt

        else:
            if self.speed > 0:
                self.speed = max(0, self.speed - self.friction * dt)

            elif self.speed < 0:
                self.speed = min(0, self.speed + self.friction * dt)

        self.speed = max(-self.max_reverse_speed, min(self.speed, self.max_speed))

        steering = 0

        if keys[pygame.K_a]:
            steering = -1

        if keys[pygame.K_d]:
            steering = 1

        # Steering becomes stronger as the car moves.
        speed_factor = min(abs(self.speed) / 100, 1.0)

        self.angle += (steering * self.steering_speed * speed_factor * dt)

        radians = math.radians(self.angle)

        direction = pygame.Vector2(math.sin(radians), -math.cos(radians))

        self.position += direction * self.speed * dt

    @property
    def x(self):
        return self.position.x

    @property
    def y(self):
        return self.position.y
