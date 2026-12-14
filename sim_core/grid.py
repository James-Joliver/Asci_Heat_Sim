from .cell import Cell

from .models import Material


perfect_insulator = Material(
    name="Perfect Insulator",
    thermal_conductivity=0.0000001,
)


class Grid:
    def __init__(self, grid_data):
        """Initialize Grid Object"""

        self.probes = grid_data.probes
        self.row = grid_data.rows + 2
        self.column = grid_data.columns + 2
        self.dimensions = [grid_data.dx, grid_data.dy, grid_data.dz]
        self.max_T = 0
        self.min_T = 0
        self.color_gradient = grid_data.color_gradient

        # Fill grid with empty insulator cells
        self.grid = [
            [
                Cell(0.0, perfect_insulator, dimensions=self.dimensions)
                for _ in range(self.row)
            ]
            for _ in range(self.column)
        ]

        # Build empty grid visual
        self.mini_grid_visual = [
            ["\033[48;5;16m \033[0m" for _ in range(self.column)]
            for _ in range(int(self.row / 2 + 0.5) + 1)
        ]

        # Clear Screen
        print("\033[2J")

    def draw_grid(self, other_print: None):
        """Generate print for frame"""

        # Find Maximum and Minimum temp across grid
        for column in range(1, self.column - 1):
            for row in range(1, self.row - 1):
                self.max_T = max(self.grid[column][row].temperature, self.max_T)
                self.min_T = min(self.grid[column][row].temperature, self.min_T)

        step = (self.max_T - self.min_T) / len(self.color_gradient)

        # Draw Frame
        self._build_mini_visual(step)
        probe_print = self._place_mini_probes(step)

        other_print_full = ""
        if other_print:
            for string in other_print:
                other_print_full = other_print_full + "\n" + string

        # Print
        output = (
            "\033[H"
            + "\n".join("".join(row) for row in self.mini_grid_visual)
            + probe_print
            + other_print_full
        )

        print(output, end="")

    def _place_mini_probes(self, step: float):
        """If probes exist place them on grid and generate temperature read text"""
        probe_print = ""
        probe_color = 21
        if self.probes:
            for probe in self.probes:
                if (
                    1 <= probe.column < self.column - 1
                    and 1 <= probe.row < self.row - 1
                    and probe.is_visible == True
                ):
                    # If the row is odd it is a bottom cell, if it is even it is a top cell
                    if probe.row % 2 == 0:
                        bottom_color = self._choose_visual(
                            self.grid[probe.column][probe.row].temperature, step
                        )
                        self.mini_grid_visual[int(probe.row / 2) + 1][probe.column] = (
                            f"\033[38;5;{probe_color};48;5;{bottom_color}m▀\033[0m"
                        )
                    else:
                        top_color = self._choose_visual(
                            self.grid[probe.column][probe.row].temperature, step
                        )
                        self.mini_grid_visual[int(probe.row / 2) + 1][probe.column] = (
                            f"\033[38;5;{top_color};48;5;{probe_color}m▀\033[0m"
                        )
            # Probe temp read text
            for probe in self.probes:
                probe_print = (
                    probe_print
                    + "\n"
                    + f"{probe.name} at Row {probe.row} Column {probe.column} temperature: {self.grid[probe.column][probe.row].temperature:.3f}"
                )
        return probe_print

    def _build_mini_visual(self, step):
        """Grid visual with half cell coloring"""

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

    def _choose_visual(self, temp: float, step: float) -> int:
        """Select color based on cell temperature"""

        # Bucket 0 for temp <= min_T + step, bucket 1 for (min_T + step, min_T + 2*step], etc.
        raw_index = int((temp - self.min_T) / step)

        # Don't pick beyond the palette boarders
        palette_index = min(max(raw_index, 0), len(self.color_gradient) - 1)
        return self.color_gradient[palette_index]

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
        """Add cells to grid as needed"""

        for column in range(column1, column2 + 1):
            for row in range(row1, row2 + 1):
                self.grid[column][row] = Cell(
                    T_0,
                    material,
                    self.dimensions,
                    q_dot,
                    is_isothermal,
                )
