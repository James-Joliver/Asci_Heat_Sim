from materials import air, steel
from sim_core import Grid, GridData, Probe, SteadyStateSolver

"""
This calculates the steady state temperature distribution of a 1mx1m flat aluminum plate 
with the following boundary conditions:
- Top Boundary: Isothermal convection 10K
- Right Boundary: Isothermal convection 10K
- Left Boundary: Isothermal convection 0K
- Bottom Boundary: Isothermal convection 0K
"""


def setup():
    ROWS = 50
    COLUMNS = 50

    dx = 0.02
    dy = 0.02
    dz = 0.02

    probes = [
        Probe("TopRight", 2, COLUMNS - 2, is_visible=True),
        Probe("Middle", 25, 25, is_visible=True),
        Probe("BottomLeft", ROWS - 3, 3, is_visible=True),
    ]

    grid_data = GridData(rows=ROWS, columns=COLUMNS, probes=probes)
    grid = Grid(grid_data)
    solver = SteadyStateSolver([dx, dy, dz])

    # ==============================================================================
    #                           Add Cells
    # ==============================================================================
    grid.add_cell(1, 1, ROWS, COLUMNS, 5.5, steel)  # Fill Grid

    # Diagonal
    grid.add_cell(1, COLUMNS, ROWS, COLUMNS, 10.0, air, is_isothermal=True)  # R Wall
    grid.add_cell(1, 1, ROWS, 1, 0.0, air, is_isothermal=True)  # L Wall
    grid.add_cell(ROWS, 1, ROWS, COLUMNS, 0.0, air, is_isothermal=True)  # Down wall
    grid.add_cell(1, 1, 1, COLUMNS, 10.0, air, is_isothermal=True)  # Up wall

    return grid, solver
