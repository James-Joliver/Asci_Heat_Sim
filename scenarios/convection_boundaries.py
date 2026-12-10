from materials import air, aluminum
from sim_core import Grid, GridSpec, Probe


def setup() -> None:
    ROWS = 50
    COLUMNS = 50
    probes = []
    world_data = GridSpec(rows=ROWS, columns=COLUMNS, probes=probes)
    grid = Grid(world_data)

    # Create Probes

    # ==============================================================================
    #                           Add Cells
    # ==============================================================================
    grid.add_cell(1, 1, ROWS, COLUMNS, 100.0, aluminum)  # Fill Grid

    # Diagonal
    grid.add_cell(1, COLUMNS, ROWS, COLUMNS, 0.0, air, is_isothermal=True)  # R Wall
    grid.add_cell(1, 1, ROWS, 1, 0.0, air, is_isothermal=True)  # L Wall
    grid.add_cell(ROWS, 1, ROWS, COLUMNS, 100.0, air, is_isothermal=True)  # Up wall
    grid.add_cell(1, 1, 1, COLUMNS, 0.0, air, is_isothermal=True)  # Down wall

    return grid
