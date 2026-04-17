from fuzzy_controller import compute_green_time
from density_webcam import detect_density
from pedestrian_detection import pedestrian_crossing
from emergency_detection import detect_emergency
from traffic_gui import TrafficGUI
from traffic_dashboard import TrafficDashboard
from traffic_graph import TrafficGraph

import importlib
import time

print("SMART TRAFFIC CONTROL SYSTEM")

# initialize GUI windows
gui = TrafficGUI()
dashboard = TrafficDashboard()
graph = TrafficGraph()

while True:

    print("\n1 Density using Webcam")
    print("2 Density Manual Input")
    print("3 Check Model Accuracy")
    print("4 Exit")

    choice = input("Enter option: ")

    # ----------------------------
    # OPTION 1 : WEBCAM INPUT
    # ----------------------------
    if choice == "1":

        mode = "webcam"

        north = detect_density("NORTH")
        south = detect_density("SOUTH")
        east = detect_density("EAST")
        west = detect_density("WEST")

    # ----------------------------
    # OPTION 2 : MANUAL INPUT
    # ----------------------------
    elif choice == "2":

        mode = "manual"

        north = int(input("Enter North density (0-100): "))
        south = int(input("Enter South density (0-100): "))
        east = int(input("Enter East density (0-100): "))
        west = int(input("Enter West density (0-100): "))

    # ----------------------------
    # OPTION 3 : ACCURACY
    # ----------------------------
    elif choice == "3":

        import accuracy_model
        importlib.reload(accuracy_model)
        continue

    elif choice == "4":

        print("System Closed")
        break

    else:

        print("Invalid option")
        continue


    # ----------------------------
    # STORE DENSITIES
    # ----------------------------
    densities = {
        "North": north,
        "South": south,
        "East": east,
        "West": west
    }

    # ----------------------------
    # UPDATE DASHBOARD
    # ----------------------------
    vehicle_counts = {
        "North": north // 5,
        "South": south // 5,
        "East": east // 5,
        "West": west // 5
    }

    dashboard.update_dashboard(vehicle_counts)

    # ----------------------------
    # UPDATE GRAPH
    # ----------------------------
    graph.update_graph(densities)


    # ----------------------------
    # CHECK TRAFFIC CONDITIONS
    # ----------------------------
    non_zero = [d for d in densities if densities[d] > 0]

    if len(non_zero) == 0:

        print("\nNo traffic detected on any road")
        ambulance = "X"

    elif len(non_zero) == 1:

        print("\nTraffic only on", non_zero[0])
        ambulance = "X"

    else:

        ambulance = input("\nAmbulance detected? (N/S/E/W or X for none): ").strip().upper()


    # ----------------------------
    # PEDESTRIAN INPUT
    # ----------------------------
    pedestrian_dir = input(
        "Pedestrian crossing direction? (N/S/E/W or X for none): "
    ).strip().upper()


    # ----------------------------
    # COMPUTE GREEN TIMES
    # ----------------------------
    times = {}

    for direction, density in densities.items():

        if density == 0:
            green_time = 5

        elif density <= 10:
            green_time = 10

        else:
            green_time = compute_green_time(density)

        times[direction] = green_time


    print("\n--- GREEN SIGNAL TIME FOR EACH DIRECTION ---")

    for d in times:
        print(d, ":", round(times[d], 2), "seconds")


    # ----------------------------
    # DEFAULT SIGNAL ORDER
    # ----------------------------
    order = sorted(densities, key=densities.get, reverse=True)


    # ----------------------------
    # EMERGENCY VEHICLE DETECTION
    # ----------------------------
    print("\nChecking for emergency vehicles...")

    emergency_detected = {
        "North": detect_emergency("NORTH"),
        "South": detect_emergency("SOUTH"),
        "East": detect_emergency("EAST"),
        "West": detect_emergency("WEST")
    }

    for road, status in emergency_detected.items():

        if status:

            print("🚑 Emergency vehicle detected on", road)

            if road in order:
                order.remove(road)

            order.insert(0, road)

            break


    # ----------------------------
    # MANUAL AMBULANCE PRIORITY
    # ----------------------------
    direction_map = {
        "N": "North",
        "S": "South",
        "E": "East",
        "W": "West"
    }

    if ambulance in direction_map:

        amb_dir = direction_map[ambulance]

        print("\n🚑 AMBULANCE PRIORITY ACTIVATED →", amb_dir)

        if amb_dir in order:
            order.remove(amb_dir)

        order.insert(0, amb_dir)


    print("\n--- SIGNAL EXECUTION ORDER ---")


    ped_map = {
        "North": "N",
        "South": "S",
        "East": "E",
        "West": "W"
    }


    # ----------------------------
    # SIGNAL EXECUTION
    # ----------------------------
    for i, d in enumerate(order, start=1):

        print("\nPreparing GREEN signal for", d)

        # pedestrian check
        if mode == "webcam" and pedestrian_dir == ped_map[d]:

            crossing = pedestrian_crossing()

            while crossing:

                print("🚶 Pedestrian crossing... waiting")

                time.sleep(2)

                crossing = pedestrian_crossing()

            print("Road cleared")
            time.sleep(2)


        green_time = int(times[d])

        print("\nStep", i, "→", d, "GREEN for", green_time, "seconds")

        # run GUI signal controller
        gui.run_signal(d, green_time)