from materials import aluminum, stone_fiber_insulator
from sim_core.grid import Grid
from sim_core.models import GridData, Probe, ColorScheme
from sim_core.solver import SteadyStateSolver

"""
This calculates the steady state temperature distribution of a 1mx1m flat aluminum plate 
with the following conitions:
- All outer boundaries: perfect insulators
- In the center there is a 0.24m insulation box 
- Inside of this box there is more aluminum that generates 10W/m^3 of heat

** Note that if you simulate for long enough, temperature distribution outside of the box
may not be seen even though it is present. This is simply because the center is so hot that
the outside is cold relative to it. Pay close attention to the probes in this one **
"""


def setup():

    ROWS = 100
    COLUMNS = 100

    dx = 0.01
    dy = 0.01
    dz = 0.01

    probes = [
        Probe("Center", 50, 50, is_visible=True),
        Probe("Right Side of Insulator", 50, 77, is_visible=True),
        Probe("Left Side of Insulator", 50, 23, is_visible=True),
    ]

    grid_data = GridData(
        rows=ROWS,
        columns=COLUMNS,
        probes=probes,
        color_gradient=ColorScheme.magma,
    )

    grid = Grid(grid_data)
    solver = SteadyStateSolver(cell_dimensions=[dx, dy, dz])

    # ==============================================================================
    #                           Add Cells
    # ==============================================================================
    grid.add_cell(1, 1, ROWS, COLUMNS, 0.0, aluminum)  # Fill grid with aluminum

    grid.add_cell(
        24, 24, ROWS - 24, COLUMNS - 24, 0.0, stone_fiber_insulator
    )  # Insulator
    grid.add_cell(
        25, 25, ROWS - 25, COLUMNS - 25, 0.0, aluminum, q_dot=1000
    )  # Aluminum center with heat generation

    return grid, solver
