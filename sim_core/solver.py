# NOTE: It might be better to just handle this as a single class with a bool.
# It would be much less messy already by just taking it out of the grid class


class Solver:
    # NOTE: Should I just have Solver own the grid or have it passed here every update?
    def __init__(self, convergence_threshold: float):

        self.convergence_threshold = convergence_threshold
        self.is_converged = False
        self.step_complete = False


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
                left = grid.grid[column - 1][row]
                right = grid.grid[column + 1][row]
                up = grid.grid[column][row - 1]
                down = grid.grid[column][row + 1]

                # Update Temperature according to steady state equation
                conduct_temp_mult = (
                    left.right_G * left.temperature
                    + right.left_G * right.temperature
                    + up.down_G * up.temperature
                    + down.up_G * down.temperature
                )

                conductivities_sum = left.right_G + right.left_G + up.down_G + down.up_G

                current.temperature = (
                    conduct_temp_mult + current.heat_generation
                ) / conductivities_sum

                diff_sum += abs(current.temp_p - current.temperature)

        if diff_sum <= self.convergence_threshold:
            self.is_converged = True


class TransientSolver(Solver):
    def __init__(self, convergence_threshold, dt):
        super().__init__(convergence_threshold)
        self.dt = dt

    def update_grid(self, grid, dt):
        # Update Each Cell
        diff_sum = 0.0

        for column in range(1, grid.column - 1):
            for row in range(1, grid.row - 1):
                current = grid.grid[column][row]
                current.temp_p = current.temperature
                left = grid.grid[column - 1][row]
                right = grid.grid[column + 1][row]
                up = grid.grid[column][row - 1]
                down = grid.grid[column][row + 1]

                conduct_temp_mult = (
                    left.right_G * left.temperature
                    + right.left_G * right.temperature
                    + up.down_G * up.temperature
                    + down.up_G * down.temperature
                )

                conductivities_sum = left.right_G + right.left_G + up.down_G + down.up_G

                F = (current.density * current.heat_capacity * current.volume) / dt

                current.temperature = (
                    conduct_temp_mult + current.heat_generation + F * current.temp_p
                ) / (F + conductivities_sum)

                diff_sum += abs(current.temp_p - current.temperature)

        if diff_sum <= self.convergence_threshold:
            self.step_complete = True
            for column in range(1, grid.column - 1):
                for row in range(1, grid.row - 1):
                    grid.grid[column][row].temp_p = grid.grid[column][row].temperature

        if diff_sum <= self.convergence_threshold:
            self.is_converged = True
