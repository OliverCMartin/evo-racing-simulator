
import pygame


class Checkpoint:

    def __init__(self, index, left, right, centre, direction):

        self.index = index
        self.left = pygame.Vector2(left)
        self.right = pygame.Vector2(right)
        self.centre = pygame.Vector2(centre)
        self.direction = pygame.Vector2(direction)


def generate_checkpoints(centreline, left_boundary, right_boundary, spacing=25):

    checkpoints = []

    # Generate checkpoints at regular intervals.
    for i in range(0, len(centreline), spacing):

        left = left_boundary[i]
        right = right_boundary[i]
        centre = centreline[i]

        # Calculate direction along the centreline.
        previous_point = pygame.Vector2(centreline[i - 1])

        next_point = pygame.Vector2(centreline[(i + 1) % len(centreline)])

        direction = (next_point - previous_point).normalize()

        checkpoints.append(Checkpoint(index=len(checkpoints), left=left, right=right, centre=centre, direction=direction))
    return checkpoints


class CheckpointTracker:

    def __init__(self, checkpoints):

        self.checkpoints = checkpoints

        # Checkpoint 0 is the start/finish line.
        # The car starts on it, so the first target is checkpoint 1.
        self.current_checkpoint = 1

        self.laps_completed = 0
        self.total_checkpoints = 0

    def check_crossing(self, previous_position, current_position):

        checkpoint = self.checkpoints[self.current_checkpoint]

        previous_position = pygame.Vector2(previous_position)
        current_position = pygame.Vector2(current_position)

        previous_side = (previous_position - checkpoint.centre).dot(checkpoint.direction)

        current_side = (current_position - checkpoint.centre).dot(checkpoint.direction)

        if not (previous_side < 0 and current_side >= 0):
            return False

        denominator = previous_side - current_side

        if abs(denominator) < 1e-9:
            return False

        t = previous_side / denominator

        crossing_position = (previous_position + (current_position - previous_position) * t)

        checkpoint_line = checkpoint.right - checkpoint.left

        if checkpoint_line.length_squared() == 0:
            return False

        projection = ((crossing_position - checkpoint.left).dot(checkpoint_line)/ checkpoint_line.length_squared())

        if not (0 <= projection <= 1):
            return False

        return True

    def update(self, previous_position, current_position):

        if not self.checkpoints:
            return False

        if self.check_crossing(previous_position, current_position):

            crossed_checkpoint = self.current_checkpoint

            self.total_checkpoints += 1
            self.current_checkpoint += 1

            if self.current_checkpoint >= len(self.checkpoints):

                self.current_checkpoint = 0
                self.laps_completed += 1

                print(f"Total laps: {self.laps_completed}")

            else:

                print(f"Checkpoint {crossed_checkpoint} completed")

            return True

        return False

