
import pygame

from track.track import Track
from renderer.renderer import Renderer
from vehicle.car import Car
from vehicle.sensors import VehicleSensors
from track.checkpoints import generate_checkpoints
from track.checkpoints import CheckpointTracker


SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
FPS = 60

def create_track_mask(track):

    mask_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT),pygame.SRCALPHA)
    mask_surface.fill((0, 0, 0, 0))

    def polygon_area(points):
        area = 0

        for i in range(len(points)):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % len(points)]

            area += x1 * y2 - x2 * y1

        return abs(area) / 2

    left_area = polygon_area(track.left_boundary)
    right_area = polygon_area(track.right_boundary)

    if left_area > right_area:
        outer_boundary = track.left_boundary
        inner_boundary = track.right_boundary
    else:
        outer_boundary = track.right_boundary
        inner_boundary = track.left_boundary

    pygame.draw.polygon(mask_surface,(255, 255, 255, 255),
        [(round(x), round(y)) for x, y in outer_boundary])

    pygame.draw.polygon(mask_surface,(0, 0, 0, 0),
        [(round(x), round(y)) for x, y in inner_boundary])

    return pygame.mask.from_surface(mask_surface)

def main():

    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()

    track = Track()
    renderer = Renderer(screen)

    track_mask = create_track_mask(track)

    car = Car(1059, 453)
    sensors = VehicleSensors()
    checkpoint_tracker = CheckpointTracker(track.checkpoints)

    running = True
    previous_status = None

    while running:

        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

        # Check whether the car is on the track
        car_position = (round(car.position.x), round(car.position.y))

        car_on_track = (0 <= car_position[0] < SCREEN_WIDTH and 0 <= car_position[1] < SCREEN_HEIGHT and track_mask.get_at(car_position) == 1)

        keys = pygame.key.get_pressed()

        previous_position = car.position.copy()

        car.update(keys, dt, car_on_track)
        checkpoint_tracker.update(previous_position,car.position)
        sensors.update(car, track_mask)

        renderer.draw(track, car, checkpoint_tracker)
        sensors.draw(screen, car)

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
