import tkinter as tk
import time

class TrafficGUI:

    def __init__(self):

        self.root = tk.Tk()
        self.root.title("Smart Traffic Intersection")

        self.signals = {}

        # grid layout for intersection
        layout = {
            "North": (0,1),
            "South": (2,1),
            "West":  (1,0),
            "East":  (1,2)
        }

        for direction,(r,c) in layout.items():

            frame = tk.Frame(self.root)
            frame.grid(row=r, column=c, padx=40, pady=40)

            tk.Label(frame,
                     text=direction,
                     font=("Arial",16,"bold")).pack()

            canvas = tk.Canvas(frame,
                               width=60,
                               height=110)

            canvas.pack()

            red = canvas.create_oval(10,10,50,40, fill="grey")
            yellow = canvas.create_oval(10,45,50,75, fill="grey")
            green = canvas.create_oval(10,80,50,110, fill="grey")

            timer = tk.Label(frame,
                             text="",
                             font=("Arial",14))

            timer.pack()

            self.signals[direction] = {
                "canvas":canvas,
                "red":red,
                "yellow":yellow,
                "green":green,
                "timer":timer
            }

        # draw intersection center
        center = tk.Label(self.root,
                          text="INTERSECTION",
                          font=("Arial",18,"bold"))

        center.grid(row=1,column=1)

        self.root.update()


    def set_all_red(self):

        for d in self.signals:

            canvas = self.signals[d]["canvas"]

            canvas.itemconfig(self.signals[d]["red"], fill="red")
            canvas.itemconfig(self.signals[d]["yellow"], fill="grey")
            canvas.itemconfig(self.signals[d]["green"], fill="grey")

            self.signals[d]["timer"].config(text="")


    def set_green(self,direction):

        for d in self.signals:

            canvas = self.signals[d]["canvas"]

            canvas.itemconfig(self.signals[d]["red"], fill="red")
            canvas.itemconfig(self.signals[d]["yellow"], fill="grey")
            canvas.itemconfig(self.signals[d]["green"], fill="grey")

        canvas = self.signals[direction]["canvas"]

        canvas.itemconfig(self.signals[direction]["red"], fill="grey")
        canvas.itemconfig(self.signals[direction]["green"], fill="green")


    def set_yellow(self,direction):

        canvas = self.signals[direction]["canvas"]

        canvas.itemconfig(self.signals[direction]["green"], fill="grey")
        canvas.itemconfig(self.signals[direction]["yellow"], fill="yellow")


    def run_signal(self,direction,seconds):

        step = 5

        for t in range(seconds,-1,-step):

            if t > 5:
                self.set_green(direction)

            elif t > 0:
                self.set_yellow(direction)

            else:
                self.set_all_red()

            self.signals[direction]["timer"].config(text=f"{t} sec")

            self.root.update()

            time.sleep(1)

        self.signals[direction]["timer"].config(text="")