from materials import aluminum, stone_fiber_insulator, steel
from sim_core import Grid, GridData, Probe, TransientSolver


def setup():
    ROWS = 50
    COLUMNS = 50

    dx = 0.02
    dy = 0.02
    dz = 0.02

    probes = [Probe("Probe1", 25, 25, is_visible=True)]
    grid_data = GridData(rows=ROWS, columns=COLUMNS, probes=probes)
    grid = Grid(grid_data)
    solver = TransientSolver(
        convergence_threshold=1e-6,
        steady_state_threshold=5e-6,
        cell_dimensions=[dx, dy, dz],
        dt=1,
    )

    # Create Probes

    # ==============================================================================
    #                           Add Cells
    # ==============================================================================
    grid.add_cell(1, 1, ROWS, COLUMNS, 0.0, aluminum)  # Fill Grid

    # grid.add_cell(
    #     19, 19, ROWS - 19, COLUMNS - 19, 0.0, stone_fiber_insulator
    # )  # Steel Center
    # grid.add_cell(20, 20, ROWS - 20, COLUMNS - 20, 0.0, steel, 1)  # Steel Center
    # Diagonal
    grid.add_cell(1, COLUMNS, ROWS, COLUMNS, 10, aluminum, is_isothermal=True)  # R Wall
    grid.add_cell(1, 1, ROWS, 1, 0.0, aluminum, is_isothermal=True)  # L Wall
    grid.add_cell(ROWS, 1, ROWS, COLUMNS, 0.0, aluminum, is_isothermal=True)  # Up wall
    grid.add_cell(1, 1, 1, COLUMNS, 10, aluminum, is_isothermal=True)  # Down wall

    return grid, solver
