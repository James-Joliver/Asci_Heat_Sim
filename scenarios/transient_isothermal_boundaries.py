from materials import aluminum
from sim_core import Grid, GridSpec, Probe, TransientSolver


def setup():
    dx = 0.001
    dy = 0.001
    dz = 0.001
    ROWS = 50
    COLUMNS = 50
    probes = [Probe("Probe1", 25, 25, "11")]
    world_data = GridSpec(rows=ROWS, columns=COLUMNS, probes=probes)
    grid = Grid(world_data)
    solver = TransientSolver(
        convergence_threshold=0.05, cell_dimensions=[dx, dy, dz], dt=0.01
    )

    # Create Probes

    # ==============================================================================
    #                           Add Cells
    # ==============================================================================
    grid.add_cell(1, 1, ROWS, COLUMNS, 0.0, aluminum)  # Fill Grid

    # Diagonal
    grid.add_cell(
        1, COLUMNS, ROWS, COLUMNS, 1000, aluminum, is_isothermal=True
    )  # R Wall
    grid.add_cell(1, 1, ROWS, 1, 0.0, aluminum, is_isothermal=True)  # L Wall
    grid.add_cell(ROWS, 1, ROWS, COLUMNS, 0.0, aluminum, is_isothermal=True)  # Up wall
    grid.add_cell(1, 1, 1, COLUMNS, 1000, aluminum, is_isothermal=True)  # Down wall

    return grid, solver
