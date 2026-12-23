from track.geometry import (catmull_rom_closed, calculate_boundaries, calculate_track_length)

from track.circuits.test_circuit import (TRACK_POINTS, TRACK_WIDTH)
from track.checkpoints import generate_checkpoints

class Track:

    def __init__(self):

        self.control_points = TRACK_POINTS
        self.width = TRACK_WIDTH

        self.centreline = catmull_rom_closed(self.control_points, samples_per_segment=20)

        (self.left_boundary, self.right_boundary) = calculate_boundaries(self.centreline, self.width)

        self.length = calculate_track_length(self.centreline)

        #one continuous road polygon.
        self.road_polygon = (self.left_boundary + list(reversed(self.right_boundary)))

        # explicitly close the polygon. Added because it would go "off Track" just before connection to the start of the track.
        self.road_polygon.append(self.road_polygon[0])

        self.start_line_left = self.left_boundary[0]
        self.start_line_right = self.right_boundary[0]

        # Generate checkpoints
        self.checkpoints = generate_checkpoints(self.centreline, self.left_boundary, self.right_boundary, spacing=25)