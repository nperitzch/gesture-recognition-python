import tkinter as tk

class GestureCanvas(tk.Canvas):
    def __init__(self, master, on_stroke_finished, **kwargs):
        super().__init__(master, **kwargs)
        self.on_stroke_finished = on_stroke_finished
        self.points: list[tuple[int, int]] = []
        
        self.bind("<ButtonPress-1>", self.on_press)
        self.bind("<B1-Motion>", self.on_move)
        self.bind("<ButtonRelease-1>", self.on_release)

    def on_press(self, event):
        self.points = [(event.x, event.y)]
    
    def on_move(self, event):
        curr = (event.x, event.y)
        if self.points:
            prev = self.points[-1]
            self.create_line(prev[0], prev[1], curr[0], curr[1])
        self.points.append(curr)
    
    def on_release(self, event):
        self.points.append((event.x, event.y))
        full_stroke = self.points
        self.points = []
        self.on_stroke_finished(full_stroke)
        
