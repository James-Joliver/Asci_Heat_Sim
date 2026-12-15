from materials import air, aluminum, stone_fiber_insulator, steel
from sim_core import Grid, GridData, Probe, SteadyStateSolver, ColorScheme

"""
This calculates the steady state temperature distribution of a 1mx1m flat aluminum plate 
with the following boundary conditions:
- Top Boundary: Isothermal convection 10K
- Right Boundary: Isothermal convection 10K
- Left Boundary: Isothermal convection 0K
- Bottom Boundary: Isothermal convection 0K
"""


def setup():
    ROWS = 100
    COLUMNS = 100

    dx = 0.01
    dy = 0.01
    dz = 0.01

    probes = [
        Probe("TopRight", 2, COLUMNS - 1, is_visible=True),
        Probe("Middle", 50, 50, is_visible=True),
        Probe("BottomLeft", ROWS - 1, 2, is_visible=True),
    ]

    grid_data = GridData(rows=ROWS, columns=COLUMNS, probes=probes)
    grid = Grid(grid_data)
    solver = SteadyStateSolver([dx, dy, dz])

    # ==============================================================================
    #                           Add Cells
    # ==============================================================================
    grid.add_cell(1, 1, ROWS, COLUMNS, 5.00, steel)  # Fill Grid

    # Diagonal
    grid.add_cell(1, COLUMNS, ROWS, COLUMNS, 10.0, air, is_isothermal=True)  # R Wall
    grid.add_cell(1, 1, ROWS, 1, 0.0, air, is_isothermal=True)  # L Wall
    grid.add_cell(ROWS, 1, ROWS, COLUMNS, 0.0, air, is_isothermal=True)  # Down wall
    grid.add_cell(1, 1, 1, COLUMNS, 10.0, air, is_isothermal=True)  # Up wall

    return grid, solver
