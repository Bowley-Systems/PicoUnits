# pylint: skip-file
""" 
Filename: introduction.py

Description:
    Introduces the mechanics of picounits via a few examples
    [Assumes: base dimensions are SI metric for (notation)]
"""

def next_step(title: str, first: bool = False):
    """ Helper functions for examples (Doesn't relate to library) """
    notation = "" if first else "\n"
    print(f"{notation}{'='*10} {title} {'='*10}")
    input(">>> Press Enter to see this example...")


next_step("0a: How to set a prefix(value:unit) pair", True)
# ------------------------------------------------------------

# Import the dimension & prefix you want to use
from picounits import LENGTH, MILLI

# Define a value:unit pair as (value, prefix, length)
william_height_m = 1.75 * LENGTH
william_height_mm = 1750 * MILLI * LENGTH

print(f"William (defined as m):  {william_height_m}")
print(f"William (defined as mm): {william_height_mm}")
print("Result: Picounits normalized both to 1.75 meters.")

next_step("0b: Due to prefix(value:unit) prefixes don't carry")
# ------------------------------------------------------------

# Import the dimension & prefix you want to use
from picounits import LENGTH, MILLI

# Square with length and height
square_length = 10 * MILLI * LENGTH
square_width = 10 * MILLI * LENGTH

# Calculates width
square_area = square_width * square_length

print(f"Square length: {square_length}, Square width: {square_width}")
print(f"Square Area: {square_area}")


next_step("1: Math Operations with value:units")
# ------------------------------------------------------------

# Import the dimension & prefix you want to use
from picounits import MASS, FORCE, KILO

lily_mass = 62.5 * MASS
car_mass = 1.5 * KILO * MASS

force_on_lily = 100 * FORCE
force_on_car = -force_on_lily

lily_acceleration = force_on_lily / lily_mass
car_acceleration = force_on_car / car_mass

print(f"Lily Acceleration: {lily_acceleration}")
print(f"Car Acceleration:   {car_acceleration}")


next_step("2: Validates the output is the correct dimension")
# ------------------------------------------------------------

# Import the quantity for type hinting, the validator for checking and dimensions to use
from picounits import Q, expects, CURRENT, VOLTAGE, RESISTANCE

@expects(RESISTANCE)
def calculate_voltage(current: Q, resistance: Q) -> Q:
    """ Calculates the voltage across an element based on v=ir (ohm's relation) """
    return current * resistance

try:
    print("Attempting calculate_voltage(10 A, 10 V)....")
    calculate_voltage(10 * CURRENT, 10 * VOLTAGE)

except Exception as err:
    print(f"`expects` catches dimension errors before they propagate: {err}")

print("Re-entry with calculate_voltage(10 A, 10 Ω)....")
print(f"Element voltage: {calculate_voltage(10 * CURRENT, 10 * RESISTANCE)}")


next_step("3: Physics with Complex Numbers (SUVAT)")
# ------------------------------------------------------------

from picounits import Q, expects, VELOCITY, TIME

@expects(VELOCITY)
def suvat(initial_velocity: Q, acceleration: Q, distance: Q) -> Q:
    """" Calculates the velocity after accelerating for a specific distance """
    square = initial_velocity ** 2 + 2 * acceleration * distance
    return square ** 0.5

# Variables with complex components
initial_velocity = (10+100j) * VELOCITY
acceleration = 2.5 * LENGTH / TIME ** 2
displacement = (10+12j) * KILO * LENGTH

final_v = suvat(initial_velocity, acceleration, displacement)
print(f"Complex Velocity Result: {final_v}")


next_step("4: Scaling Lists/Arrays with Units")
# ------------------------------------------------------------

from picounits import VOLTAGE, KILO, VOLTAGE

# You can scale a list of values directly by a unit
voltages = [1, 2, 3] * VOLTAGE
high_voltages = [10, 20, 30] * KILO * VOLTAGE

print(f"Standard Voltages: {voltages}")
print(f"High Voltages (kV scaled): {high_voltages}")


next_step("5: Derived Energy Calculation")
# ------------------------------------------------------------

from picounits import Q, expects, ENERGY

@expects(ENERGY)
def kinetic_energy(mass: Q, velocity: Q) -> Q:
    """ Calculates the kinetic energy of the projectile """
    return 0.5 * mass * velocity ** 2

Projectile_Mass = 12 * MASS
energy = kinetic_energy(Projectile_Mass, final_v)
print(f"Final Kinetic Energy: {energy}")


next_step("6: Parser (introduction.uiv)")
# ------------------------------------------------------------

from math import pi
from pathlib import Path

from picounits.extensions import Parser

BASE_DIR = Path(__file__).parent
library = BASE_DIR / "introduction.uiv"

parameters = Parser.open(library)
parameters.info()

axial_length = parameters.stator.pole.axial_length
outer_radius = parameters.stator.pole.outer_radius
volume = pi * outer_radius ** 2 * axial_length

print("Calculating pole volume using parameters")
print(f"Pole Volume: {volume}")


next_step("7: Parser (introduction.ut)")
# ------------------------------------------------------------

from pathlib import Path

from picounits import VOLTAGE, CURRENT, TIME
from picounits.extensions import Parser
from picounits.configuration.management import get_derived_units

BASE_DIR = Path(__file__).parent
derived_units = BASE_DIR / "introduction.ut"

# Imports and displays derived units
Parser.import_derived(derived_units)
derived_units = get_derived_units()

print(f"Derived Unit: [")
for item in derived_units:
    print(f"    {1 * item},")

print("]")

voltage = 10 * VOLTAGE
current = 10 * CURRENT
power = 10 * VOLTAGE * CURRENT
energy = power * 1 * TIME

# The notion now has the derived units within `derived.ut` instead of fundamental notion
print(f"power: {power}, energy: {energy}")


next_step("8: Debugging with derived units")
# ------------------------------------------------------------

from picounits import KILO, POWER, TIME

# Defines some constants
power = 10 * KILO * POWER
energy = power * 1 * TIME

# Shows the different print outs
print(f"Derived Notion: {power}, {energy}")
print(f"Fundamental (.fundamental): {power.fundamental}, {energy.fundamental}")
print(f"Stripped (.stripped): {power.stripped}, {energy.stripped}")


next_step("9: Debugging via construction trace")
# ------------------------------------------------------------

from picounits import LENGTH, MASS, CURRENT, TIME, FLUX_DENSITY

# Charged particle entering a magnetic field
charge = 1.5 * CURRENT * TIME
velocity = 1.25 * LENGTH / TIME
field = 200 * FLUX_DENSITY
radius = 4.2 * LENGTH
mass = 3.2 * MASS

# Computes the lorentz force & prints
force = charge * velocity * field
print(f"lorentz force: {force} \n")

# Quality trace for that operation.
force.info()

next_step("10: Validation Boundary Class")
# ------------------------------------------------------------

from picounits import Q, strip_quantity
from picounits import VELOCITY, LENGTH, TIME, KILO

# Defines some constants
initial_velocity = 10 * VELOCITY
acceleration = 2.5 * LENGTH / TIME ** 2

print(f"Qualities for `MyClass`: {initial_velocity}, {acceleration}")

class MyClass:
    def __init__(self, velocity: Q, acceleration: Q) -> None:
        """ Initializes the class and validates and strips units """
        # Constant variables
        self.velocity = strip_quantity(velocity, VELOCITY)
        self.acceleration = strip_quantity(acceleration, LENGTH / TIME ** 2)
        
    def calculate_vel(self, time: Q) -> Q:
        """ Calculates the velocity in raw floats """
        time = strip_quantity(time, TIME)
        
        # Raw floats (Intended for numerically heavy tasks)
        velocity = self.velocity + time * self.acceleration
    
        # Re-attach quality after computation
        return velocity * VELOCITY

Example = MyClass(initial_velocity, acceleration)

# Calculates the velocity at 10 units of time
time = 10 * TIME
output = Example.calculate_vel(time)

print(f"Output of MyClass.calculate_vel(time): {output} @ {time}")
print('-' * 65)
print("[NOTE]: Review the implementation for this example: Line 185-222")

print("\n" + "=" * 30)
print("Tutorial Complete!")
# ------------------------------------------------------------
