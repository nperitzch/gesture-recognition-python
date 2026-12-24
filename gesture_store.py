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
        