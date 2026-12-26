from pathlib import Path

Point = tuple[int, int]
fPoint = tuple[float, float]


def load_classes(path: Path) -> list[str]:
    classes = []
    
    with open(path, "r") as f:
        for line in f:
            name = line.strip()
            if name:
                classes.append(name)
    return classes

def write_gesture(path: Path, label: str, points: list[Point]) -> None:
    coords = ""
    for x, y in points:
        coords += f"{x} {y} "
    
    with open(path, "a") as f:
        f.write(f"{label} {coords}\n")

def delete_last_gesture(path: Path) -> str | None:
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
        