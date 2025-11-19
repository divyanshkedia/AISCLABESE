import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

speed = ctrl.Antecedent(np.arange(0, 101, 1), 'speed')        # km/h
distance = ctrl.Antecedent(np.arange(0, 101, 1), 'distance')  # meters
brake = ctrl.Consequent(np.arange(0, 101, 1), 'brake')        # %



speed['low'] = fuzz.trimf(speed.universe, [0, 0, 40])
speed['medium'] = fuzz.trimf(speed.universe, [20, 50, 80])
speed['high'] = fuzz.trimf(speed.universe, [60, 80, 100])
speed['very_high'] = fuzz.trimf(speed.universe, [80, 100, 100])


distance['very_close'] = fuzz.trimf(distance.universe, [0, 0, 25])
distance['close'] = fuzz.trimf(distance.universe, [10, 30, 50])
distance['medium'] = fuzz.trimf(distance.universe, [40, 60, 80])
distance['far'] = fuzz.trimf(distance.universe, [70, 100, 100])

brake['very_low'] = fuzz.trimf(brake.universe, [0, 0, 25])
brake['low'] = fuzz.trimf(brake.universe, [10, 30, 50])
brake['medium'] = fuzz.trimf(brake.universe, [40, 60, 80])
brake['high'] = fuzz.trimf(brake.universe, [70, 100, 100])

rule1 = ctrl.Rule(distance['far'] & speed['low'], brake['very_low'])
rule2 = ctrl.Rule(distance['far'] & speed['medium'], brake['low'])
rule3 = ctrl.Rule(distance['medium'] & speed['medium'], brake['medium'])
rule4 = ctrl.Rule(distance['medium'] & speed['high'], brake['medium'])
rule5 = ctrl.Rule(distance['close'] & speed['high'], brake['high'])
rule6 = ctrl.Rule(distance['very_close'] & speed['very_high'], brake['high'])
rule7 = ctrl.Rule(distance['medium'] & speed['low'], brake['low'])
rule8 = ctrl.Rule(distance['close'] & speed['medium'], brake['high'])
rule9 = ctrl.Rule(distance['far'] & speed['very_high'], brake['medium'])
rule10 = ctrl.Rule(distance['very_close'] & speed['low'], brake['high'])


brake_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5,
                                 rule6, rule7, rule8, rule9, rule10])
brake_sim = ctrl.ControlSystemSimulation(brake_ctrl)

# Get user input for speed and distance
try:
    user_speed = float(input("Enter current speed (km/h): "))
    user_distance = float(input("Enter distance to obstacle (meters): "))

    # Validate input ranges
    if not (0 <= user_speed <= 100):
        print("Speed must be between 0 and 100 km/h.")
    elif not (0 <= user_distance <= 100):
        print("Distance must be between 0 and 100 meters.")
    else:
        brake_sim.input['speed'] = user_speed
        brake_sim.input['distance'] = user_distance

        brake_sim.compute()

        print(f"Recommended Brake Power: {brake_sim.output['brake']:.2f}%")

except ValueError:
    print("Invalid input. Please enter numerical values for speed and distance.")


import matplotlib.pyplot as plt
speed.view()
distance.view()
brake.view(sim=brake_sim)
plt.show()