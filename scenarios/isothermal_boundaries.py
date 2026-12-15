from materials import aluminum
from sim_core import Probe, Grid, GridData
from sim_core.solver import SteadyStateSolver

"""
This calculates the steady state temperature distribution of a 1mx1m flat aluminum plate 
with the following boundary conditions:
- Top Boundary: Isothermal 100K
- Right Boundary: Isothermal 100K
- Left Boundary: Isothermal 0K
- Bottom Boundary: Isothermal 0K
"""


def setup():
    ROWS = 100
    COLUMNS = 100

    dx = 0.01
    dy = 0.01
    dz = 0.01

    # Create Probes
    probes = [Probe("Probe1", 25, 25, is_visible=False)]
    grid_data = GridData(rows=ROWS, columns=COLUMNS, probes=probes)
    grid = Grid(grid_data)
    solver = SteadyStateSolver(cell_dimensions=[dx, dy, dz])

    # ==============================================================================
    #                           Add Cells
    # ==============================================================================
    grid.add_cell(1, 1, ROWS, COLUMNS, 50.0, aluminum)  # Fill Grid

    # Diagonal
    grid.add_cell(
        1, COLUMNS, ROWS, COLUMNS, 100.0, aluminum, is_isothermal=True
    )  # R Wall
    grid.add_cell(1, 1, ROWS, 1, 0.0, aluminum, is_isothermal=True)  # L Wall
    grid.add_cell(
        ROWS, 1, ROWS, COLUMNS, 0.0, aluminum, is_isothermal=True
    )  # Down wall
    grid.add_cell(1, 1, 1, COLUMNS, 100.0, aluminum, is_isothermal=True)  # Up wall

    return grid, solver
