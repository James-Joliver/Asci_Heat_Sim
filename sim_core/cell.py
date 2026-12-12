class Cell:
    """Contains all required information that each cell needs"""

    def __init__(
        self,
        T_0,
        material,
        dimensions,
        q_dot=0.0,
        is_isothermal=False,
    ):

        # Transient Conditions
        self.temperature = T_0
        self.temp_p = T_0

        # Material Properties
        self.density = material.density
        self.heat_capacity = material.heat_capacity
        self.thermal_conductivity = material.thermal_conductivity
        self.q_dot = q_dot
        self.left_G = 0
        self.right_G = 0
        self.up_G = 0
        self.down_G = 0
        self.total_G = 0

        # Cell Type
        self.name = material.name
        self.is_isothermal = is_isothermal
        self.is_convection = material.is_convection
