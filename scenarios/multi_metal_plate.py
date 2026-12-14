from materials import aluminum, stone_fiber_insulator
from sim_core import Grid, GridData, Probe, SteadyStateSolver

"""
This calculates the steady state temperature distribution of a 1mx1m flat aluminum plate 
with the following conditions:
- Top Boundary: Isothermal 100K
- Right Boundary: Isothermal 100K
- Left Boundary: Isothermal 0K
- Bottom Boundary: Isothermal 0K
- In the center of the plate there is a block of insulation
"""


def setup():
    ROWS = 50
    COLUMNS = 50

    dx = 0.02
    dy = 0.02
    dz = 0.02

    # Create Probes
    probes = [Probe("Probe_1", 25, 25, is_visible=True)]
    world_data = GridData(rows=ROWS, columns=COLUMNS, probes=probes)
    grid = Grid(world_data)
    solver = SteadyStateSolver([dx, dy, dz])

    # ==============================================================================
    #                           Add Cells
    # ==============================================================================
    grid.add_cell(1, 1, ROWS, COLUMNS, 0.0, aluminum)  # Fill Grid
    grid.add_cell(
        15, 15, ROWS - 15, COLUMNS - 15, 0.0, stone_fiber_insulator
    )  # Steel Center

    # Diagonal
    grid.add_cell(
        1, COLUMNS, ROWS, COLUMNS, 100.0, aluminum, is_isothermal=True
    )  # R Wall
    grid.add_cell(1, 1, ROWS, 1, 0.0, aluminum, is_isothermal=True)  # L Wall
    grid.add_cell(ROWS, 1, ROWS, COLUMNS, 0.0, aluminum, is_isothermal=True)  # Up wall
    grid.add_cell(1, 1, 1, COLUMNS, 100.0, aluminum, is_isothermal=True)  # Down wall

    return grid, solver
