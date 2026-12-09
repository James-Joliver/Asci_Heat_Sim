from .cell import Cell
from .models import Material


insulator_material = Material(
    name="Perfect Insulator",
    thermal_conductivity=0.0,
)


# TODO: Instead of breaking out the Grid and Cells into their own different objects
# I should make a new Solver Class. This will handle all of the computation
# I can make multiple solvers (SteadyStateSolver, TransientSolver)
# Importantly I should remove the task of computing cell temp from each cell and just compute it in the solver class
# The cells should just hold their individual data, Temp, Type, Visual?


class new_Grid:
    def __init__(self, world_specs):

        self.row = world_specs.rows + 2
        self.column = world_specs.columns + 2
        self.dimensions = [world_specs.dx, world_specs.dy, world_specs.dz]
        self.max_T = 0
        self.min_T = 0
        self.convergence_threshold = world_specs.convergence_threshold
        self.is_converged = False
        # self.is_transient = world_specs.is_transient
        self.step_complete = False
        self.dt = world_specs.dt

        self.grid = [
            [
                Cell(0.0, insulator_material, dimensions=self.dimensions)
                for _ in range(self.row)
            ]
            for _ in range(self.column)
        ]
        self.grid_visual = [
            [self.grid[column][row].visual for column in range(self.column)]
            for row in range(self.row)
        ]

        # Clear Screen
        print("\033[2J")

    def draw_grid(self, other_print=None, probes=None):

        # generate grid_visual
        for column in range(1, self.column - 1):
            for row in range(1, self.row - 1):
                self.max_T = max(self.grid[column][row].temperature, self.max_T)
                self.min_T = min(self.grid[column][row].temperature, self.min_T)

        step = (self.max_T - self.min_T) / 10

        for column in range(1, self.column - 1):
            for row in range(1, self.row - 1):
                color = self._choose_visual(self.grid[column][row].temperature, step)
                self.grid_visual[row][column] = f"\033[48;5;{color}m  \033[0m"

        # Place Probes
        probe_print = ""
        if probes:
            for probe in probes:
                if (
                    1 <= probe.column < self.column - 1
                    and 1 <= probe.row < self.row - 1
                ):
                    self.grid_visual[probe.row][probe.column] = probe.visual
            for probe in probes:
                probe_print = (
                    probe_print
                    + "\n"
                    + f"{probe.name} at Row {probe.row} Column {probe.column} temperature: {self.grid[probe.column][probe.row].temperature:.3f}"
                )

                # "██"

        other_print_full = ""

    def _choose_visual(self, temp, step):

        # TODO: Move this elsewhere so it only gets made one time
        # Pass it to __init__ so you can choose different gradients
        thermal_color_dict = {
            1: 17,
            2: 53,
            3: 89,
            4: 125,
            5: 166,
            6: 202,
            7: 208,
            8: 214,
            9: 220,
            10: 226,
            11: 229,
        }
        if step <= 0.05:
            return thermal_color_dict[1]
        if temp <= self.min_T + step:
            return thermal_color_dict[2]
        elif temp > self.min_T + step and temp <= self.min_T + step * 2:
            return thermal_color_dict[3]
        elif temp > self.min_T + step * 2 and temp <= self.min_T + step * 3:
            return thermal_color_dict[4]
        elif temp > self.min_T + step * 3 and temp <= self.min_T + step * 4:
            return thermal_color_dict[5]
        elif temp > self.min_T + step * 4 and temp <= self.min_T + step * 5:
            return thermal_color_dict[6]
        elif temp > self.min_T + step * 5 and temp <= self.min_T + step * 6:
            return thermal_color_dict[7]
        elif temp > self.min_T + step * 6 and temp <= self.min_T + step * 7:
            return thermal_color_dict[8]
        elif temp > self.min_T + step * 7 and temp <= self.min_T + step * 8:
            return thermal_color_dict[9]
        elif temp > self.min_T + step * 8 and temp <= self.min_T + step * 9:
            return thermal_color_dict[10]
        elif temp > self.min_T + step * 9:
            return thermal_color_dict[11]

        return 16

    def add_cell(
        self,
        row1,
        column1,
        row2,
        column2,
        T_0,
        material,
        q_dot=0.0,
        is_isothermal=False,
    ):

        for column in range(column1, column2 + 1):
            for row in range(row1, row2 + 1):
                self.grid[column][row] = Cell(
                    T_0,
                    material,
                    self.dimensions,
                    q_dot,
                    is_isothermal,
                    self.is_transient,  # not sure how the different cells should be handled?
                )


class SteadyStateGrid(new_Grid):
    def update_grid(self):
        # Update Each Cell
        diff_sum = 0.0

        for column in range(1, self.column - 1):
            for row in range(1, self.row - 1):
                current = self.grid[column][row]
                T_p = current.temperature
                left = self.grid[column - 1][row]
                right = self.grid[column + 1][row]
                up = self.grid[column][row - 1]
                down = self.grid[column][row + 1]

                current.update(left, right, up, down)
                diff_sum += abs(T_p - current.temperature)

        if diff_sum <= self.convergence_threshold:
            self.is_converged = True


class TransientGrid(new_Grid):
    def update_grid(self, dt=None):
        # Update Each Cell
        diff_sum = 0.0

        for column in range(1, self.column - 1):
            for row in range(1, self.row - 1):
                current = self.grid[column][row]
                T_p = current.temperature
                left = self.grid[column - 1][row]
                right = self.grid[column + 1][row]
                up = self.grid[column][row - 1]
                down = self.grid[column][row + 1]

                current.update(left, right, up, down, dt)
                diff_sum += abs(T_p - current.temperature)

        if diff_sum <= self.convergence_threshold:
            self.step_complete = True
            for column in range(1, self.column - 1):
                for row in range(1, self.row - 1):
                    self.grid[column][row].temp_p = self.grid[column][row].temperature

        if diff_sum <= self.convergence_threshold:
            self.is_converged = True


class Grid:
    def __init__(self, world_specs):

        self.row = world_specs.rows + 2
        self.column = world_specs.columns + 2
        self.dimensions = [world_specs.dx, world_specs.dy, world_specs.dz]
        self.max_T = 0
        self.min_T = 0
        self.convergence_threshold = world_specs.convergence_threshold
        self.is_converged = False
        self.is_transient = world_specs.is_transient
        self.step_complete = False
        self.dt = world_specs.dt

        self.grid = [
            [
                Cell(0.0, insulator_material, dimensions=self.dimensions)
                for _ in range(self.row)
            ]
            for _ in range(self.column)
        ]
        self.grid_visual = [
            [self.grid[column][row].visual for column in range(self.column)]
            for row in range(self.row)
        ]

        # Clear Screen
        print("\033[2J")

    def update_grid(self, dt=None):
        # Update Each Cell
        diff_sum = 0.0

        for column in range(1, self.column - 1):
            for row in range(1, self.row - 1):
                current = self.grid[column][row]
                T_p = current.temperature
                left = self.grid[column - 1][row]
                right = self.grid[column + 1][row]
                up = self.grid[column][row - 1]
                down = self.grid[column][row + 1]

                current.update(left, right, up, down, dt)
                diff_sum += abs(T_p - current.temperature)

        if self.is_transient and diff_sum <= self.convergence_threshold:
            self.step_complete = True
            for column in range(1, self.column - 1):
                for row in range(1, self.row - 1):
                    self.grid[column][row].temp_p = self.grid[column][row].temperature

        if diff_sum <= self.convergence_threshold:
            self.is_converged = True

    def draw_grid(self, other_print=None, probes=None):

        # generate grid_visual
        for column in range(1, self.column - 1):
            for row in range(1, self.row - 1):
                self.max_T = max(self.grid[column][row].temperature, self.max_T)
                self.min_T = min(self.grid[column][row].temperature, self.min_T)

        step = (self.max_T - self.min_T) / 10

        for column in range(1, self.column - 1):
            for row in range(1, self.row - 1):
                color = self._choose_visual(self.grid[column][row].temperature, step)
                self.grid_visual[row][column] = f"\033[48;5;{color}m  \033[0m"

        # Place Probes
        probe_print = ""
        if probes:
            for probe in probes:
                if (
                    1 <= probe.column < self.column - 1
                    and 1 <= probe.row < self.row - 1
                ):
                    self.grid_visual[probe.row][probe.column] = probe.visual
            for probe in probes:
                probe_print = (
                    probe_print
                    + "\n"
                    + f"{probe.name} at Row {probe.row} Column {probe.column} temperature: {self.grid[probe.column][probe.row].temperature:.3f}"
                )

                # "██"

        other_print_full = ""

        # Draw Frame
        if other_print:
            for string in other_print:
                other_print_full = other_print_full + "\n" + string

        output = (
            "\033[H"
            + "\n".join("".join(row) for row in self.grid_visual)
            + probe_print
            + other_print_full
        )

        print(output, end="")

    def _choose_visual(self, temp, step):

        # TODO: Move this elsewhere so it only gets made one time
        # Pass it to __init__ so you can choose different gradients
        thermal_color_dict = {
            1: 17,
            2: 53,
            3: 89,
            4: 125,
            5: 166,
            6: 202,
            7: 208,
            8: 214,
            9: 220,
            10: 226,
            11: 229,
        }
        if step <= 0.05:
            return thermal_color_dict[1]
        if temp <= self.min_T + step:
            return thermal_color_dict[2]
        elif temp > self.min_T + step and temp <= self.min_T + step * 2:
            return thermal_color_dict[3]
        elif temp > self.min_T + step * 2 and temp <= self.min_T + step * 3:
            return thermal_color_dict[4]
        elif temp > self.min_T + step * 3 and temp <= self.min_T + step * 4:
            return thermal_color_dict[5]
        elif temp > self.min_T + step * 4 and temp <= self.min_T + step * 5:
            return thermal_color_dict[6]
        elif temp > self.min_T + step * 5 and temp <= self.min_T + step * 6:
            return thermal_color_dict[7]
        elif temp > self.min_T + step * 6 and temp <= self.min_T + step * 7:
            return thermal_color_dict[8]
        elif temp > self.min_T + step * 7 and temp <= self.min_T + step * 8:
            return thermal_color_dict[9]
        elif temp > self.min_T + step * 8 and temp <= self.min_T + step * 9:
            return thermal_color_dict[10]
        elif temp > self.min_T + step * 9:
            return thermal_color_dict[11]

        return 16

    def add_cell(
        self,
        row1,
        column1,
        row2,
        column2,
        T_0,
        material,
        q_dot=0.0,
        is_isothermal=False,
    ):

        for column in range(column1, column2 + 1):
            for row in range(row1, row2 + 1):
                self.grid[column][row] = Cell(
                    T_0,
                    material,
                    self.dimensions,
                    q_dot,
                    is_isothermal,
                    self.is_transient,
                )
