class Solver:
    def __init__(
        self, cell_dimensions: list[float], convergence_threshold: float = 1e-6
    ):

        self.convergence_threshold = convergence_threshold
        self.is_converged = False
        self.step_complete = False
        self.cell_dimensions = cell_dimensions
        self.dx = cell_dimensions[0]
        self.dy = cell_dimensions[1]
        self.dz = cell_dimensions[2]

        self.cell_volume = self.dx * self.dy * self.dz

        self.max_T = 0
        self.min_T = 0
        self.max_temp_diff = 0

    def conductance_calc(self, grid):
        """function to give each cell its directional conductances"""

        for column in range(1, grid.column - 1):
            for row in range(1, grid.row - 1):
                current = grid.grid[column][row]

                left = grid.grid[column - 1][row]
                right = grid.grid[column + 1][row]
                up = grid.grid[column][row - 1]
                down = grid.grid[column][row + 1]

                current.left_G = self._calculate_conductance(current, left)
                current.right_G = self._calculate_conductance(current, right)
                current.up_G = self._calculate_conductance(current, up)
                current.down_G = self._calculate_conductance(current, down)
                current.total_G = (
                    current.left_G + current.right_G + current.up_G + current.down_G
                )
                self.max_T = max(self.max_T, current.temperature)
                self.min_T = min(self.min_T, current.temperature)

    def _calculate_conductance(self, current, other_cell):
        """calculate the conductance for a cell"""
        if current.is_convection:
            return 0
        elif other_cell.is_convection:
            conductance = other_cell.conv_coef * self.dy * self.dz
        else:
            k1 = current.thermal_conductivity
            k2 = other_cell.thermal_conductivity
            k = (2 * k1 * k2) / (k1 + k2)
            conductance = (k * self.dy * self.dz) / self.dx
        return conductance


class SteadyStateSolver(Solver):
    def update_temps(self, grid):
        """Update Each Cell's Temperature"""
        max_T = float("-inf")
        min_T = float("inf")
        max_temp_diff = 0.0

        for column in range(1, grid.column - 1):
            for row in range(1, grid.row - 1):
                cells = grid.grid
                current = cells[column][row]
                if current.is_isothermal:
                    continue

                current.temp_p = current.temperature

                # ∑G_f*T_f
                conduct_temp_mult = (
                    current.left_G * cells[column - 1][row].temperature
                    + current.right_G * cells[column + 1][row].temperature
                    + current.up_G * cells[column][row - 1].temperature
                    + current.down_G * cells[column][row + 1].temperature
                )

                # ∑G_f
                conductivities_sum = current.total_G

                # Solving for current temperature
                current.temperature = (
                    conduct_temp_mult + (current.q_dot * self.cell_volume)
                ) / conductivities_sum

                max_temp_diff = max(
                    max_temp_diff, abs(current.temperature - current.temp_p)
                )
                max_T = max(max_T, current.temperature)
                min_T = min(min_T, current.temperature)

        temp_span = max_T - min_T
        if temp_span <= 1e-10:
            # Uniform temperature field
            self.is_converged = max_temp_diff <= self.convergence_threshold
        else:
            # converged if the maximum difference in temp between frames (normalized by total temp range)
            # is less than given number
            norm_max_temp_diff = max_temp_diff / temp_span
            self.is_converged = norm_max_temp_diff <= self.convergence_threshold


class TransientSolver(Solver):
    def __init__(
        self,
        steady_state_threshold: float,
        cell_dimensions: list[float],
        dt: float,
        real_end_time: float = -1,
        convergence_threshold: float = 1e-6,
    ):
        super().__init__(cell_dimensions, convergence_threshold)
        self.real_end_time = real_end_time
        self.dt = dt
        self.steady_state_threshold = steady_state_threshold
        self.step_complete = False
        self.frame_temp_p = 0

    def update_grid(self, grid):
        """Update Each Cell"""
        max_temp_diff = 0.0
        max_T = float("-inf")
        min_T = float("inf")
        cells = grid.grid

        for column in range(1, grid.column - 1):
            for row in range(1, grid.row - 1):
                current = cells[column][row]
                if current.is_isothermal:
                    continue

                loop_temp_p = current.temperature

                # ∑G_f*T_f
                conduct_temp_mult = (
                    current.left_G * cells[column - 1][row].temperature
                    + current.right_G * cells[column + 1][row].temperature
                    + current.up_G * cells[column][row - 1].temperature
                    + current.down_G * cells[column][row + 1].temperature
                )

                # ∑G_f
                conductivities_sum = current.total_G

                # \rho * c_p * V / dt
                F = (
                    current.density * current.heat_capacity * self.cell_volume
                ) / self.dt

                # Solving for current temperature
                current.temperature = (
                    conduct_temp_mult
                    + (current.q_dot * self.cell_volume)
                    + F * current.temp_p
                ) / (F + conductivities_sum)

                max_temp_diff = max(
                    max_temp_diff, abs(current.temperature - loop_temp_p)
                )
                max_T = max(max_T, current.temperature)
                min_T = min(min_T, current.temperature)

        temp_span = max_T - min_T
        temp_span = temp_span if temp_span > 1e-10 else 1.0

        # Check for convergence
        if (max_temp_diff / temp_span) <= self.convergence_threshold:
            self.step_complete = True
            max_frame_diff = 0.0
            for column in range(1, grid.column - 1):
                for row in range(1, grid.row - 1):
                    current = cells[column][row]
                    max_frame_diff = max(
                        max_frame_diff, abs(current.temperature - current.temp_p)
                    )
            if (max_frame_diff / self.dt) / temp_span <= self.steady_state_threshold:
                self.is_converged = True
            else:
                for column in range(1, grid.column - 1):
                    for row in range(1, grid.row - 1):
                        current = cells[column][row]
                        if not current.is_isothermal:
                            current.temp_p = current.temperature
