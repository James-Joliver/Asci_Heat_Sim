class Cell:
    def __init__(
        self,
        T_0,
        material,
        dimensions,
        q_dot=0.0,
        is_isothermal=False,
    ):
        self.temperature = T_0
        self.temp_p = T_0
        self.name = material.name
        self.is_isothermal = is_isothermal
        self.density = material.density
        self.heat_capacity = material.heat_capacity

        # NOTE: Move this logic to solver?
        dx = dimensions[0]
        dy = dimensions[1]
        dz = dimensions[2]

        if material.is_convection == True:
            conv_coef = material.convection_coef
            self.left_G = conv_coef * dy * dz
            self.right_G = conv_coef * dy * dz
            self.up_G = conv_coef * dx * dz
            self.down_G = conv_coef * dx * dz
        else:
            k = material.thermal_conductivity
            self.left_G = (k * dy * dz) / dx
            self.right_G = (k * dy * dz) / dx
            self.up_G = (k * dx * dz) / dy
            self.down_G = (k * dx * dz) / dy

        self.volume = dx * dy * dz
        self.heat_generation = q_dot * self.volume
