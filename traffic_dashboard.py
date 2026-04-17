import tkinter as tk

class TrafficDashboard:

    def __init__(self):

        self.root = tk.Toplevel()
        self.root.title("Traffic Monitoring Dashboard")

        self.labels = {}
        self.frames = {}

        directions = ["North","South","East","West"]

        for i,d in enumerate(directions):

            frame = tk.Frame(self.root,
                             bd=3,
                             relief="ridge",
                             padx=20,
                             pady=20)

            frame.grid(row=0,column=i,padx=20,pady=20)

            title = tk.Label(frame,
                             text=d,
                             font=("Arial",16,"bold"))

            title.pack()

            vehicles = tk.Label(frame,
                                text="Vehicles: 0",
                                font=("Arial",14))

            vehicles.pack()

            density = tk.Label(frame,
                               text="Density: 0%",
                               font=("Arial",14))

            density.pack()

            self.labels[d] = {
                "vehicles":vehicles,
                "density":density
            }

            self.frames[d] = frame

        self.root.update()


    def update_dashboard(self,vehicle_counts):

        # find most congested road
        max_road = max(vehicle_counts,key=vehicle_counts.get)

        for d in vehicle_counts:

            vehicles = vehicle_counts[d]
            density = min(vehicles * 5,100)

            self.labels[d]["vehicles"].config(
                text=f"Vehicles: {vehicles}"
            )

            self.labels[d]["density"].config(
                text=f"Density: {density}%"
            )

            # highlight most congested road
            if d == max_road:
                self.frames[d].config(bg="red")
            else:
                self.frames[d].config(bg="lightgrey")

        self.root.update()