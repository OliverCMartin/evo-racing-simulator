import math


def catmull_rom_closed(points, samples_per_segment=20):

    if len(points) < 4:
        raise ValueError("At least four control points are required.")

    result = []
    count = len(points)

    for i in range(count):

        p0 = points[(i - 1) % count]
        p1 = points[i]
        p2 = points[(i + 1) % count]
        p3 = points[(i + 2) % count]

        for step in range(samples_per_segment):
            t = step / samples_per_segment
            t2 = t * t
            t3 = t2 * t

            x = 0.5 * (
                2 * p1[0]
                + (-p0[0] + p2[0]) * t
                + (2*p0[0] - 5*p1[0] + 4*p2[0] - p3[0]) * t2
                + (-p0[0] + 3*p1[0] - 3*p2[0] + p3[0]) * t3
            )

            y = 0.5 * (
                2 * p1[1]
                + (-p0[1] + p2[1]) * t
                + (2*p0[1] - 5*p1[1] + 4*p2[1] - p3[1]) * t2
                + (-p0[1] + 3*p1[1] - 3*p2[1] + p3[1]) * t3
            )

            result.append((x, y))

    return result



def calculate_boundaries(centreline, track_width):

    half_width = track_width / 2

    left_boundary = []
    right_boundary = []

    count = len(centreline)

    for i in range(count):

        previous_point = centreline[(i - 1) % count]
        current_point = centreline[i]
        next_point = centreline[(i + 1) % count]

        # Calculate incoming and outgoing directions.
        dx1 = current_point[0] - previous_point[0]
        dy1 = current_point[1] - previous_point[1]

        dx2 = next_point[0] - current_point[0]
        dy2 = next_point[1] - current_point[1]

        length1 = math.hypot(dx1, dy1)
        length2 = math.hypot(dx2, dy2)

        if length1 == 0 or length2 == 0:
            raise ValueError("Duplicate centreline points detected.")

        # Normalise both directions.
        dx1 /= length1
        dy1 /= length1

        dx2 /= length2
        dy2 /= length2

        # Calculate the normals.
        normal1 = (-dy1, dx1)
        normal2 = (-dy2, dx2)

        # Average the normals to create a smooth join.
        normal_x = normal1[0] + normal2[0]
        normal_y = normal1[1] + normal2[1]

        normal_length = math.hypot(normal_x, normal_y)

        if normal_length == 0:
            normal_x, normal_y = normal1
        else:
            normal_x /= normal_length
            normal_y /= normal_length

        current_x, current_y = current_point

        left_boundary.append((current_x + normal_x * half_width, current_y + normal_y * half_width))

        right_boundary.append((current_x - normal_x * half_width, current_y - normal_y * half_width))

    return left_boundary, right_boundary



def calculate_track_length(centreline):

    total_length = 0.0
    count = len(centreline)

    for i in range(count):
        current = centreline[i]
        following = centreline[(i + 1) % count]

        total_length += math.dist(current, following)

    return total_length