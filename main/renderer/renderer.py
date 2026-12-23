import pygame

class Renderer:

    def __init__(self, screen):

        self.screen = screen

        self.GRASS = (35, 105, 55)
        self.ROAD = (65, 68, 72)
        self.ROAD_EDGE = (235, 235, 235)
        self.CENTRELINE = (115, 118, 120)
        self.START_LINE = (255, 255, 255)

    def draw(self, track, car=None):

        self.screen.fill(self.GRASS)

        pygame.draw.polygon(self.screen, self.ROAD, self.pixel_points(track.road_polygon))

        pygame.draw.aalines(self.screen, self.ROAD_EDGE, True, self.pixel_points(track.left_boundary))

        pygame.draw.aalines(self.screen, self.ROAD_EDGE, True, self.pixel_points(track.right_boundary))

        # centreline.
        pygame.draw.aalines(self.screen, self.CENTRELINE, True, self.pixel_points(track.centreline))

        # start/finish line.
        self.draw_start_line(track)

        if car is not None:
            self.draw_car(car)

    def draw_start_line(self, track):

        start = (round(track.start_line_left[0]), round(track.start_line_left[1]))

        end = (round(track.start_line_right[0]), round(track.start_line_right[1]))

        pygame.draw.line(self.screen, self.START_LINE, start, end, 5)


    def draw_start_line(self, track):

        start = (round(track.start_line_left[0]),round(track.start_line_left[1]))

        end = (round(track.start_line_right[0]), round(track.start_line_right[1]))

        pygame.draw.line(self.screen, self.START_LINE, start, end, 5)

    def draw_car(self, car):

        rotated_image = pygame.transform.rotate(car.image, -car.angle)

        image_rect = rotated_image.get_rect(center=(round(car.position.x), round(car.position.y)))

        self.screen.blit(rotated_image, image_rect)

    def pixel_points(self, points):
        return [(round(x), round(y))
                for x, y in points]