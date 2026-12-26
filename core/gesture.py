import math

Point = tuple[int, int]
fPoint = tuple[float, float]


class Gesture:
    def __init__(self, label, points) -> None:
        self.label = label
        self.points = points



    def features(self, M: int) -> list[float]:
        deduped = dedup_adjacent(self.points)
        sampled = uniform_sampling(deduped, M)
        centered = center_points(sampled, M)
        scaled = scale_points(centered)
        feature_vector = flatten(scaled)

        return feature_vector


def is_gesture_okay(points: list[Point]) -> bool:
    deduped: list[Point] = []

    deduped = dedup_adjacent(points)
    
    if len(deduped) < 2:
        return False

    length = 0.0
    for i in range(1, len(deduped)):
        x0, y0 = deduped[i-1]
        x1, y1 = deduped[i]
        length += math.hypot(x1-x0, y1-y0)
    
    if length < 10.0:
        return False
    return True


def dedup_adjacent(points: list[Point]) -> list[Point]:
    deduped = []
    for point in points:
        if not deduped or point != deduped[-1]:
            deduped.append(point)
    return deduped

def calculate_lengths(points: list[Point]) -> tuple[float, list[float]]:
    if len(points) < 2:
        raise ValueError("Expected at least 2 points")

    s = 0.0
    s_list = [0.0]

    last_point = points[0]
    for point in points[1:]: 
        distance = math.hypot(point[0] - last_point[0] ,point[1] - last_point[1])

        s = s + distance
        s_list.append(s)
        last_point = point
    return (s_list[-1], s_list) 

def uniform_sampling(points: list[Point], M: int) -> list[fPoint]:
    if M < 2:
        raise ValueError("M must be at least 2") 
    
    if not is_gesture_okay(points):
        raise ValueError("Gesture is too short, and can't be sampled")
    
    length, s_list = calculate_lengths(points) 
    
    sampled_points = []
    
    for k in range(M):
        if k == M - 1:
            last_point = (float(points[-1][0]), float(points[-1][1]))
            sampled_points.append(last_point)
            continue
        
        d_k = (k * length) / (M - 1)
        
        #nadi s_i <= d_k <= s_i+1
        for i in range(len(s_list) - 1):
            if d_k > s_list[i+1]:
                continue
            
            u = (d_k - s_list[i]) / (s_list[i+1] - s_list[i])
            t_i = points[i]
            t_next = points[i+1]
            
            p_x = t_i[0] + u*(t_next[0] - t_i[0])
            p_y = t_i[1] + u*(t_next[1] - t_i[1])
            sampled_points.append((p_x, p_y))
            break
    
    return sampled_points

def center_points(points: list[fPoint], M: int) -> list[fPoint]:
    centered_points = []

    sum_x = 0
    sum_y = 0
    for point in points:
        sum_x += point[0]
        sum_y += point[1]
    
    center = (sum_x / M, sum_y / M)
    
    for point in points:
        c_p = (point[0] - center[0], point[1] - center[1])
        centered_points.append(c_p)
    
    return centered_points

def scale_points(centered_points: list[fPoint]) -> list[fPoint]:
    
    max_coord = 0.0
    
    for x, y in centered_points:
        max_coord = max(max_coord, abs(x), abs(y))
    if max_coord == 0.0:
        raise ValueError("Max of scaled points can't be 0") 
    
    scaled_points = []
    for x, y in centered_points:
        scaled_points.append((x / max_coord, y / max_coord))
    
    return scaled_points 

def flatten(points: list[fPoint]) -> list[float]:
    flattened = []

    for x,y in points:
        flattened.append(x)
        flattened.append(y)
    
    return flattened