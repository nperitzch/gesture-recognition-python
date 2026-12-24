import math
from pathlib import Path


def load_classes(path):
    classes = []
    
    with open(path, "r") as f:
        for line in f:
            name = line.strip()
            if name:
                classes.append(name)
    return classes

def is_gesture_okay(points):
    deduped: list[tuple[int, int]] = []

    for point in points:
        if not deduped or point != deduped[-1]:
            deduped.append(point)
    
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

def write_gesture(path, label, points):
    coords = ""
    for x, y in points:
        coords += f"{x} {y} "
    
    with open(path, "a") as f:
        f.write(f"{label} {coords}\n")

def delete_last_gesture(path):
    path = Path(path)
    if not path.exists():
        return None
    
    lines = []
    with open(path, "r") as f:
        for line in f:
            if line.strip():
                lines.append(line.strip())
    if not lines:
        return None

    removed_line = lines.pop()
    
    with open(path, "w") as f:
        for line in lines:
            f.write(f"{line}\n")
            
    class_label = removed_line.split()[0]
    return class_label
        