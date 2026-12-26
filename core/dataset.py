from pathlib import Path
from .gesture import Gesture, flatten, is_gesture_okay


def load_gestures(path: Path) -> list[Gesture]:
    gestures: list[Gesture] = []
    
    with open(path, "r") as f:
        for line in f:
            parts = line.strip().split()
            
            if not parts:
                continue
            
            label = parts[0]
            coords = parts[1:]
            points = []

            if len(coords) % 2 != 0:
                raise ValueError("Length of features should be even (x + y)")           

            for i in range(0, len(coords), 2):
                point = (int(coords[i]), int(coords[i+1]))
                points.append(point)
            gestures.append(Gesture(label, points)) 

    return gestures


def create_line(features: list[float], label: list[int]) -> str:
    feat_str = " ".join(str(feat) for feat in features)
    label_str = " ".join(str(cl) for cl in label)
    return f"{feat_str} {label_str}\n"

def write_dataset(path: Path, gestures: list[Gesture], classes: list[str], M: int, with_reversed: bool = False) -> None:

    with open(path, "w") as f:
        f.write(f"# M {M}\n")
        f.write(f"# razredi {' '.join(classes)}\n")
        
        for gesture in gestures:
            if gesture.label not in classes:
                raise ValueError(f"Unknown class label: {gesture.label}")
            if not is_gesture_okay(gesture.points):
                continue

            gesture_label = one_hot(gesture.label, classes)    
            gesture_features = gesture.features(M)
            line = create_line(gesture_features, gesture_label) 
            f.write(line)

            if with_reversed:
                gesture_features_reversed = reverse_features(gesture_features)
                line = create_line(gesture_features_reversed, gesture_label)
                f.write(line)
    


def reverse_features(features: list[float]) -> list[float]:
    if len(features) % 2 != 0:
        raise ValueError("Length of features should be even (x + y)")
    

    points = []
    for i in range(0, len(features), 2):
        points.append((features[i], features[i+1]))
    points.reverse()

    return flatten(points)



def one_hot(label: str, classes: list[str]) -> list[int]:
    if label not in classes:
        raise ValueError(f"Unknown class label: {label}")    

    encoding = [0] * len(classes) 
    encoding[classes.index(label)] = 1 
     
    return encoding