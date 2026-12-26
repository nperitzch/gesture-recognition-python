import sys
import tkinter as tk
from pathlib import Path

from ui.gesture_canvas import GestureCanvas
from gesture_store import load_classes, write_gesture, delete_last_gesture
from core.gesture import is_gesture_okay

class Recorder:
    def __init__(self, root: tk.Tk, classes: list[str], gestures_file: Path):
        self.root = root
        self.classes = classes
        self.gestures_file = gestures_file
        self.selected_class = tk.StringVar(value=classes[0] if classes else "")
        self.status_var = tk.StringVar(value="Draw a gesture on the canvas")
        
        top_bar = tk.Frame(root)
        top_bar.pack(fill=tk.X, padx=6, pady=6)
        
        tk.Label(top_bar, text="Class: ").pack(side=tk.LEFT)
        
        selector = tk.OptionMenu(top_bar, self.selected_class, *classes)
        selector.pack(side=tk.LEFT, padx=(4,10))

        undo_btn = tk.Button(top_bar, text="Undo last", command=self.remove_last)
        undo_btn.pack(side=tk.LEFT)

        self.canvas = GestureCanvas(
            root,
            on_stroke_finished=self.handle_stroke,
            width = 500,
            height = 300,
            bg="white"
        )
        self.canvas.pack(padx=8, pady=(0, 6))
        tk.Label(root, textvariable=self.status_var, anchor="w").pack(fill=tk.X, padx=8, pady=(0, 6))

    def remove_last(self): 
        removed_class = delete_last_gesture(self.gestures_file)
        if removed_class is None:
            self.status_var.set("Nothing to delete")
            return
        self.status_var.set(f"Undone gesture for class {removed_class}") 

    def handle_stroke(self, points):
        if not is_gesture_okay(points):
            self.status_var.set("Gesture is too short")
            return
        label = self.selected_class.get()
        write_gesture(self.gestures_file, label, points)
        self.status_var.set(f"Saved '{label}' to file")
        self.canvas.delete("all")

def main():
    if len(sys.argv) != 3:
        print("Usage: python snimanje.py <nazivi.txt> <geste.txt>")
        sys.exit(1)

    classes = load_classes(Path(sys.argv[1]))
    gestures_file = Path(sys.argv[2])

    root = tk.Tk()
    root.title("Program 1 - Snimanje gesti")
    Recorder(root, classes, gestures_file)
    root.mainloop()

main()