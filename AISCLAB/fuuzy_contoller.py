import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Define fuzzy input variables
distance = ctrl.Antecedent(np.arange(0, 101, 1), 'distance')  # 0–100 meters
speed = ctrl.Antecedent(np.arange(0, 101, 1), 'speed')        # 0–100 km/h
brake_power = ctrl.Consequent(np.arange(0, 101, 1), 'brake_power')

# Membership functions for distance
distance['small'] = fuzz.trimf(distance.universe, [0, 0, 25])
distance['medium'] = fuzz.trimf(distance.universe, [15, 35, 55])
distance['high'] = fuzz.trimf(distance.universe, [45, 65, 85])
distance['very_high'] = fuzz.trimf(distance.universe, [75, 100, 100])

# Membership functions for speed
speed['small'] = fuzz.trimf(speed.universe, [0, 0, 25])
speed['medium'] = fuzz.trimf(speed.universe, [15, 35, 55])
speed['high'] = fuzz.trimf(speed.universe, [45, 65, 85])
speed['very_high'] = fuzz.trimf(speed.universe, [75, 100, 100])

# Membership functions for brake power
brake_power['small'] = fuzz.trimf(brake_power.universe, [0, 0, 25])
brake_power['medium'] = fuzz.trimf(brake_power.universe, [15, 35, 55])
brake_power['high'] = fuzz.trimf(brake_power.universe, [45, 65, 85])
brake_power['very_high'] = fuzz.trimf(brake_power.universe, [75, 100, 100])

# Fuzzy rule base (4x4 FAM table)
rule1 = ctrl.Rule(distance['small'] & speed['small'], brake_power['medium'])
rule2 = ctrl.Rule(distance['small'] & speed['medium'], brake_power['high'])
rule3 = ctrl.Rule(distance['small'] & speed['high'], brake_power['very_high'])
rule4 = ctrl.Rule(distance['small'] & speed['very_high'], brake_power['very_high'])

rule5 = ctrl.Rule(distance['medium'] & speed['small'], brake_power['small'])
rule6 = ctrl.Rule(distance['medium'] & speed['medium'], brake_power['medium'])
rule7 = ctrl.Rule(distance['medium'] & speed['high'], brake_power['high'])
rule8 = ctrl.Rule(distance['medium'] & speed['very_high'], brake_power['very_high'])

rule9 = ctrl.Rule(distance['high'] & speed['small'], brake_power['small'])
rule10 = ctrl.Rule(distance['high'] & speed['medium'], brake_power['small'])
rule11 = ctrl.Rule(distance['high'] & speed['high'], brake_power['medium'])
rule12 = ctrl.Rule(distance['high'] & speed['very_high'], brake_power['high'])

rule13 = ctrl.Rule(distance['very_high'] & speed['small'], brake_power['small'])
rule14 = ctrl.Rule(distance['very_high'] & speed['medium'], brake_power['small'])
rule15 = ctrl.Rule(distance['very_high'] & speed['high'], brake_power['medium'])
rule16 = ctrl.Rule(distance['very_high'] & speed['very_high'], brake_power['high'])

# Control system creation
braking_ctrl = ctrl.ControlSystem([
    rule1, rule2, rule3, rule4,
    rule5, rule6, rule7, rule8,
    rule9, rule10, rule11, rule12,
    rule13, rule14, rule15, rule16
])

braking = ctrl.ControlSystemSimulation(braking_ctrl)

# Example input: distance = 30m, speed = 70 km/h
braking.input['distance'] = 30
braking.input['speed'] = 70

# Compute output
braking.compute()

print(f"Recommended Brake Power: {braking.output['brake_power']:.2f}%")

# Visualize output membership
brake_power.view(sim=braking)