from pathlib import Path
from gesture import Gesture, flatten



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
            for i in range(0, len(coords)-1 , 2):
                point = (int(coords[i]), int(coords[i+1]))
                points.append(point)
            gestures.append(Gesture(label, points)) 

    return gestures

def write_dataset(path: Path, gestures: list[Gesture], classes: list[str], M: int, with_reversed: bool = False):

    with open(path, "w") as f:
        f.write(f"# M {M}\n")
        f.write(f"# razredi {classes}\n")
        
        for gesture in gestures:
            gesture_label = one_hot(gesture.label, classes)    
            gesture_features = gesture.features(M)
            


def reverse_features(features: list[float]) -> list[float]:
    points = []
    for i in range(0, len(features), 2):
        points.append((features[i], features[i+1]))
    points.reverse()

    return flatten(points)



def one_hot(label, classes) -> list[int]:
    encoding = [0] * len(classes) 
    encoding[classes.index(label)] = 1 
     
    return encoding