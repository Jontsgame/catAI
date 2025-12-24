import os
from PIL import Image, ImageDraw, ImageTk
import tkinter as tk
from tkinter import filedialog

class ImageCircleEditor:
    def __init__(self, folder):
        self.folder = folder
        self.files = [f for f in os.listdir(folder) if f.lower().endswith((".jpg",".png",".jpeg"))]
        self.index = 0

        self.root = tk.Tk()
        self.root.title("Katze einkreisen")
        self.canvas = tk.Canvas(self.root)
        self.canvas.pack()

        self.load_image()

        self.start_x = None
        self.start_y = None
        self.circle = None

        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.root.bind("<Return>", self.save_and_next)

        self.root.mainloop()

    def load_image(self):
        path = os.path.join(self.folder, self.files[self.index])
        self.img = Image.open(path)
        self.tkimg = ImageTk.PhotoImage(self.img)
        self.canvas.config(width=self.tkimg.width(), height=self.tkimg.height())
        self.canvas.create_image(0,0,anchor="nw",image=self.tkimg)

    def on_click(self, event):
        self.start_x = event.x
        self.start_y = event.y
        if self.circle:
            self.canvas.delete(self.circle)
            self.circle = None

    def on_drag(self, event):
        if self.start_x is not None:
            if self.circle:
                self.canvas.delete(self.circle)
            r = max(abs(event.x - self.start_x), abs(event.y - self.start_y))
            self.circle = self.canvas.create_oval(
                self.start_x - r, self.start_y - r, self.start_x + r, self.start_y + r,
                outline="red", width=2
            )

    def save_and_next(self, event):
        if self.circle:
            x0, y0, x1, y1 = self.canvas.coords(self.circle)
            draw = ImageDraw.Draw(self.img)
            draw.ellipse([x0, y0, x1, y1], outline="red", width=3)
            path = os.path.join(self.folder, self.files[self.index])
            self.img.save(path)  # überschreibt Originalbild
        self.index += 1
        if self.index >= len(self.files):
            print("Fertig!")
            self.root.destroy()
        else:
            self.canvas.delete("all")
            self.load_image()

if __name__ == "__main__":
    folder = filedialog.askdirectory(title="Wähle deinen data-Ordner")
    if folder:
        ImageCircleEditor(folder)
