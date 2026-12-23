
import pygame

from track.track import Track
from renderer.renderer import Renderer
from vehicle.car import Car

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

    running = True
    previous_status = None

    while running:

        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

        mouse_position = pygame.mouse.get_pos()
        mouse_x, mouse_y = mouse_position

        # Check collision against road mask.
        on_track = (0 <= mouse_x < SCREEN_WIDTH and 0 <= mouse_y < SCREEN_HEIGHT and track_mask.get_at(mouse_position) == 1)

        keys = pygame.key.get_pressed()
        car.update(keys, dt)

        renderer.draw(track, car)

        # Temp track detector using the mouse
        detection_colour = ((40, 255, 80) if on_track else (255, 60, 60))

        pygame.draw.circle(screen, detection_colour, mouse_position, 8)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
