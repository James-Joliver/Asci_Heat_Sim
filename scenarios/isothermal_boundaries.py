from materials import aluminum
from sim_core import Probe, Grid, GridData
from sim_core.solver import SteadyStateSolver


def setup():
    ROWS = 50
    COLUMNS = 50

    dx = 0.02
    dy = 0.02
    dz = 0.02

    # Create Probes
    probes = [Probe("Probe1", 25, 25, is_visible=True)]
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
    grid.add_cell(ROWS, 1, ROWS, COLUMNS, 0.0, aluminum, is_isothermal=True)  # Up wall
    grid.add_cell(1, 1, 1, COLUMNS, 100.0, aluminum, is_isothermal=True)  # Down wall

    return grid, solver
