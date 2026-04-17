def check_ambulance():

    amb = input("Is ambulance detected? (press A if yes): ")

    if amb.lower() == "a":
        return True
    else:
        return False