from sim_core import Material

aluminum = Material(
    name="Aluminum", thermal_conductivity=201, heat_capacity=897, density=2700
)
steel = Material(name="Steel", thermal_conductivity=58, heat_capacity=490, density=7850)
insulator = Material(
    name="Insulator", thermal_conductivity=0.033, heat_capacity=900, density=100
)
air = Material(name="air", is_convection=True, convection_coef=10)
