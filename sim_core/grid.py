from .cell import Cell
from .models import Material


insulator_material = Material(
    name="Perfect Insulator",
    thermal_conductivity=0.0,
)


class Grid:
    def __init__(self, world_specs):

        self.probes = world_specs.probes
        self.row = world_specs.rows + 2
        self.column = world_specs.columns + 2
        self.dimensions = [world_specs.dx, world_specs.dy, world_specs.dz]
        self.max_T = 0
        self.min_T = 0
        self.is_mini = world_specs.is_mini

        self.grid = [
            [
                Cell(0.0, insulator_material, dimensions=self.dimensions)
                for _ in range(self.row)
            ]
            for _ in range(self.column)
        ]
        self.grid_visual = [
            ["\033[48;5;16m  \033[0m" for _ in range(self.column)]
            for _ in range(self.row)
        ]

        self.mini_grid_visual = [
            ["\033[48;5;16m \033[0m" for _ in range(self.column)]
            for _ in range(int(self.row / 2 + 0.5) + 1)
        ]

        # Clear Screen
        print("\033[2J")

    def draw_grid(self, other_print=None):

        # generate grid_visual
        # for column in range(1, self.column - 1):
        #     for row in range(1, self.row - 1):
        #         self.max_T = max(self.grid[column][row].temperature, self.max_T)
        #         self.min_T = min(self.grid[column][row].temperature, self.min_T)
        #
        # step = (self.max_T - self.min_T) / 10
        #
        # for column in range(1, self.column - 1):
        #     for row in range(1, self.row - 1):
        #         color = self._choose_visual(self.grid[column][row].temperature, step)
        #         self.grid_visual[row][column] = f"\033[48;5;{color}m  \033[0m"
        #
        # Place Probes
        # probe_print = ""
        # if self.probes:
        #     for probe in self.probes:
        #         if (
        #             1 <= probe.column < self.column - 1
        #             and 1 <= probe.row < self.row - 1
        #         ):
        #             self.grid_visual[probe.row][probe.column] = (
        #                 "\033[48;5;160m" + probe.visual + "\033[0m"
        #             )
        #     for probe in self.probes:
        #         probe_print = (
        #             probe_print
        #             + "\n"
        #             + f"{probe.name} at Row {probe.row} Column {probe.column} temperature: {self.grid[probe.column][probe.row].temperature:.3f}"
        #         )
        #
        #         # "██"

        # Standard Print
        # output = (
        #     "\033[H"
        #     + "\n".join("".join(row) for row in self.grid_visual)
        #     + probe_print
        #     + other_print_full
        # )
        for column in range(1, self.column - 1):
            for row in range(1, self.row - 1):
                self.max_T = max(self.grid[column][row].temperature, self.max_T)
                self.min_T = min(self.grid[column][row].temperature, self.min_T)

        step = (self.max_T - self.min_T) / 10

        self._build_mini_visual(step)
        probe_print = self._place_mini_probes(step)

        # Draw Frame
        other_print_full = ""
        if other_print:
            for string in other_print:
                other_print_full = other_print_full + "\n" + string

        # Mini Print
        output = (
            "\033[H"
            + "\n".join("".join(row) for row in self.mini_grid_visual)
            + probe_print
            + other_print_full
        )

        print(output, end="")

    def _place_mini_probes(self, step):
        probe_print = ""
        if self.probes:
            for probe in self.probes:
                if (
                    1 <= probe.column < self.column - 1
                    and 1 <= probe.row < self.row - 1
                ):
                    # If the row is odd it is a bottom cell, if it is even it is a top cell
                    if probe.row % 2 == 0:
                        bottom_color = self._choose_visual(
                            self.grid[probe.column][probe.row].temperature, step
                        )
                        self.mini_grid_visual[int(probe.row / 2) + 1][probe.column] = (
                            f"\033[38;5;{160};48;5;{bottom_color}m▀\033[0m"
                        )
                    else:
                        top_color = self._choose_visual(
                            self.grid[probe.column][probe.row].temperature, step
                        )
                        self.mini_grid_visual[int(probe.row / 2) + 1][probe.column] = (
                            f"\033[38;5;{top_color};48;5;{160}m▀\033[0m"
                        )
            for probe in self.probes:
                probe_print = (
                    probe_print
                    + "\n"
                    + f"{probe.name} at Row {probe.row} Column {probe.column} temperature: {self.grid[probe.column][probe.row].temperature:.3f}"
                )
        return probe_print

    def _build_mini_visual(self, step):

        # generate grid_visual

        for column in range(1, self.column - 1):
            for row in range(1, self.row - 1, 2):
                top_color = self._choose_visual(
                    self.grid[column][row].temperature, step
                )
                bottom_color = self._choose_visual(
                    self.grid[column][row + 1].temperature, step
                )
                self.mini_grid_visual[int(row / 2) + 1][column] = (
                    f"\033[38;5;{top_color};48;5;{bottom_color}m▀\033[0m"
                )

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
                    # self.is_transient,
                )
