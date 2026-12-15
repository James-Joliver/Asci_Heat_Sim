from materials import aluminum, stone_fiber_insulator, steel
from sim_core import Grid, GridData, Probe, TransientSolver

"""
This calculates the transient temperature distribution of a 1mx1m flat aluminum plate 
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

    probes = [Probe("Probe1", 50, 50, is_visible=True)]
    grid_data = GridData(rows=ROWS, columns=COLUMNS, probes=probes)
    grid = Grid(grid_data)
    solver = TransientSolver(
        convergence_threshold=1e-6,
        steady_state_threshold=5e-6,
        cell_dimensions=[dx, dy, dz],
        dt=1,
        real_end_time=3000,
    )

    # ==============================================================================
    #                           Add Cells
    # ==============================================================================
    grid.add_cell(1, 1, ROWS, COLUMNS, 50.0, aluminum)  # Fill Grid

    # Diagonal
    grid.add_cell(
        1, COLUMNS, ROWS, COLUMNS, 100, aluminum, is_isothermal=True
    )  # R Wall
    grid.add_cell(1, 1, ROWS, 1, 0.0, aluminum, is_isothermal=True)  # L Wall
    grid.add_cell(ROWS, 1, ROWS, COLUMNS, 0.0, aluminum, is_isothermal=True)  # Up wall
    grid.add_cell(1, 1, 1, COLUMNS, 100, aluminum, is_isothermal=True)  # Down wall

    return grid, solver
