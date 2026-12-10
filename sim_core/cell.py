class Cell:
    def __init__(
        self,
        T_0,
        material,
        dimensions,
        q_dot=0.0,
        is_isothermal=False,
        is_transient=False,
    ):
        self.temperature = T_0
        self.temp_p = T_0
        self.name = material.name
        code = 16
        self.visual = f"\033[48;5;{code}m  \033[0m"
        self.is_isothermal = is_isothermal
        self.is_transient = is_transient

        self.density = material.density
        self.heat_capacity = material.heat_capacity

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
        # if self.is_transient:
        #     self.F = (material.density * material.heat_capacity * volume) / dt

    # NOTE: This and down would get removed in my proposed structure
    def update(self, left, right, up, down, dt=None):
        # TODO: Incorperate harmonic average of thermal conductivies when on conductivity boundary
        if self.is_isothermal == True:
            return

        if self.is_transient:
            self._transient_temp(left, right, up, down, dt)
        else:
            self._steady_state_temp(left, right, up, down)

    def _steady_state_temp(self, left, right, up, down):
        conduct_temp_mult = (
            left.right_G * left.temperature
            + right.left_G * right.temperature
            + up.down_G * up.temperature
            + down.up_G * down.temperature
        )

        conductivities_sum = left.right_G + right.left_G + up.down_G + down.up_G

        self.temperature = (
            conduct_temp_mult + self.heat_generation
        ) / conductivities_sum

    def _transient_temp(self, left, right, up, down, dt):
        conduct_temp_mult = (
            left.right_G * left.temperature
            + right.left_G * right.temperature
            + up.down_G * up.temperature
            + down.up_G * down.temperature
        )

        conductivities_sum = left.right_G + right.left_G + up.down_G + down.up_G

        F = (self.density * self.heat_capacity * self.volume) / dt

        self.temperature = (
            conduct_temp_mult + self.heat_generation + F * self.temp_p
        ) / (F + conductivities_sum)
