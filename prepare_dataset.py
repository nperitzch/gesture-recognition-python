import sys
from pathlib import Path
from gesture_store import load_classes
from core.dataset import load_gestures, write_dataset
from core.gesture import (
    Gesture,
    calculate_lengths,
    center_points,
    dedup_adjacent,
    flatten,
    is_gesture_okay,
    scale_points,
    uniform_sampling
)


def run_example_test(example_path: Path, M: int = 5) -> None:
    gestures = load_gestures(example_path)
    if not gestures:
        raise ValueError("No gestures found")
    
    gesture = gestures[0]
    raw_points = gesture.points
    deduped = dedup_adjacent(raw_points)
    total_length, _= calculate_lengths(deduped)
    
    step = total_length / (M - 1)
    sampled = uniform_sampling(deduped, M)
    
    mean_x = sum(x for x,_ in sampled) / len(sampled)
    mean_y = sum(y for _,y in sampled) / len(sampled)
    
    centered = center_points(sampled, M)
    max_coord = max(max(abs(x), abs(y)) for x,y in centered)
    
    scaled = scale_points(centered)
    feats = flatten(scaled)

    coords_str = " ".join(f"{x} {y}" for x, y in raw_points)
    print(f"Sirova gesta: {gesture.label} {coords_str}")
    print("Točke bez ponavljanja:", " ".join(f"({x}, {y})" for x, y in deduped))
    print(f"Duljina D = {total_length:.6f}, razmak D/(M-1) = {step:.6f}")
    print(f"Reprezentativne točke (M = {M}):")
    for idx, (x, y) in enumerate(sampled):
        print(f"T{idx} = ({x:.6f}, {y:.6f})")
    print(f"Središte = ({mean_x:.6f}, {mean_y:.6f})")
    print(f"m = {max_coord:.6f}")
    print("Značajke:", " ".join(f"{v:.6f}" for v in feats))

    short_points = [(5, 5), (5, 5), (8, 9)]
    short_str = " ".join(f"({x}, {y})" for x, y in short_points)
    status = "odbačena" if not is_gesture_okay(short_points) else "prihvaćena"
    print(f"Prekratka gesta {short_str}: {status}")
        



def main():
    # class names file
    # gestures file
    # M
    # features out file
    # reverse_gestures bool
    if len(sys.argv) < 5:
        print("Usage: python prepare_dataset.py <nazivi.txt> <geste.txt> M <features.txt> (double_gestures)")
        sys.exit(1)
    classes = load_classes(Path(sys.argv[1]))
    gestures = load_gestures(Path(sys.argv[2]))
    M = int(sys.argv[3])
    features_file = Path(sys.argv[4])
    reverse_gestures = False
    
    if len(sys.argv) == 6:
        flag_value = sys.argv[5].strip().lower()
        if flag_value == "true":
            reverse_gestures = True
        
    write_dataset(path=features_file,
                  gestures=gestures,
                  classes=classes,
                  M=M,
                  with_reversed=reverse_gestures
    )
    
    # run_example_test(Path(sys.argv[2]), M)

main()