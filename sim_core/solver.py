class Solver:
    # NOTE: Should I just have Solver own the grid or have it passed here every update?
    def __init__(self, convergence_threshold: float, cell_dimensions):

        self.convergence_threshold = convergence_threshold
        self.is_converged = False
        self.step_complete = False
        self.cell_dimensions = cell_dimensions
        self.dx = cell_dimensions[0]
        self.dy = cell_dimensions[1]
        self.dz = cell_dimensions[2]

        self.cell_volume = self.dx * self.dy * self.dz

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

    def _calculate_conductance(self, current, other_cell):
        if other_cell.is_convection:
            conductance = other_cell.conv_coef * self.dy * self.dz
        else:
            k1 = current.thermal_conductivity
            k2 = other_cell.thermal_conductivity
            k = (2 * k1 * k2) / (k1 + k2)
            conductance = (k * self.dy * self.dz) / self.dx
        return conductance


class SteadyStateSolver(Solver):
    def update_temps(self, grid):
        # Update Each Cell
        diff_sum = 0.0

        for column in range(1, grid.column - 1):
            for row in range(1, grid.row - 1):
                current = grid.grid[column][row]
                if current.is_isothermal:
                    continue

                current.temp_p = current.temperature
                left_temp = grid.grid[column - 1][row].temperature
                right_temp = grid.grid[column + 1][row].temperature
                up_temp = grid.grid[column][row - 1].temperature
                down_temp = grid.grid[column][row + 1].temperature

                # Update Temperature according to steady state equation
                conduct_temp_mult = (
                    current.right_G * left_temp
                    + current.left_G * right_temp
                    + current.down_G * up_temp
                    + current.up_G * down_temp
                )

                conductivities_sum = (
                    current.right_G + current.left_G + current.down_G + current.up_G
                )

                current.temperature = (
                    conduct_temp_mult + (current.q_dot * self.cell_volume)
                ) / conductivities_sum

                diff_sum += abs(current.temp_p - current.temperature)

        if diff_sum <= self.convergence_threshold:
            self.is_converged = True


class TransientSolver(Solver):
    def __init__(self, convergence_threshold, cell_dimensions, dt):
        super().__init__(convergence_threshold, cell_dimensions)
        self.dt = dt
        self.step_complete = False
        self.frame_temp_p = 0

    def update_grid(self, grid, dt):
        # Update Each Cell
        diff_sum = 0.0

        for column in range(1, grid.column - 1):
            for row in range(1, grid.row - 1):
                current = grid.grid[column][row]
                if current.is_isothermal:
                    continue

                loop_temp_p = current.temperature

                left_temp = grid.grid[column - 1][row].temperature
                right_temp = grid.grid[column + 1][row].temperature
                up_temp = grid.grid[column][row - 1].temperature
                down_temp = grid.grid[column][row + 1].temperature

                conduct_temp_mult = (
                    current.right_G * left_temp
                    + current.left_G * right_temp
                    + current.down_G * up_temp
                    + current.up_G * down_temp
                )

                conductivities_sum = (
                    current.right_G + current.left_G + current.down_G + current.up_G
                )

                F = (current.density * current.heat_capacity * self.cell_volume) / dt

                current.temperature = (
                    conduct_temp_mult
                    + (current.q_dot * self.cell_volume)
                    + F * current.temp_p
                ) / (F + conductivities_sum)

                diff_sum += abs(loop_temp_p - current.temperature)

        if diff_sum <= self.convergence_threshold:
            self.step_complete = True
            frame_temp = 0
            for column in range(1, grid.column - 1):
                for row in range(1, grid.row - 1):
                    frame_temp += grid.grid[column][row].temperature
                    grid.grid[column][row].temp_p = grid.grid[column][row].temperature
            if abs(frame_temp - self.frame_temp_p) <= self.convergence_threshold:
                self.is_converged = True
            else:
                self.frame_temp_p = frame_temp
