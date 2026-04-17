import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

density = ctrl.Antecedent(np.arange(0,101,1),'density')
green_time = ctrl.Consequent(np.arange(0,61,1),'green_time')

density['low'] = fuzz.trimf(density.universe,[0,0,40])
density['medium'] = fuzz.trimf(density.universe,[20,50,80])
density['high'] = fuzz.trimf(density.universe,[60,100,100])

green_time['short'] = fuzz.trimf(green_time.universe,[5,10,20])
green_time['medium'] = fuzz.trimf(green_time.universe,[20,30,40])
green_time['long'] = fuzz.trimf(green_time.universe,[40,50,60])

rule1 = ctrl.Rule(density['low'], green_time['short'])
rule2 = ctrl.Rule(density['medium'], green_time['medium'])
rule3 = ctrl.Rule(density['high'], green_time['long'])

traffic_ctrl = ctrl.ControlSystem([rule1,rule2,rule3])
traffic_sim = ctrl.ControlSystemSimulation(traffic_ctrl)

def compute_green_time(d):

    traffic_sim.input['density'] = d
    traffic_sim.compute()

    return traffic_sim.output['green_time']