import matplotlib.pyplot as plt

class TrafficGraph:

    def __init__(self):

        self.history = {
            "North":[],
            "South":[],
            "East":[],
            "West":[]
        }

    def update_graph(self,densities):

        for d in densities:
            self.history[d].append(densities[d])

        plt.clf()

        for d in self.history:
            plt.plot(self.history[d],label=d)

        plt.title("Traffic Density Over Time")
        plt.xlabel("Cycle")
        plt.ylabel("Density")

        plt.legend()

        plt.pause(0.01)