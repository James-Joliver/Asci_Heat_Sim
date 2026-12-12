from materials import aluminum, stone_fiber_insulator, steel

# from sim_core import Grid, GridSpec, Probe, SteadyStateSolver, ColorScheme
from sim_core.grid import Grid
from sim_core.models import GridSpec, Probe, ColorScheme
from sim_core.solver import SteadyStateSolver


def setup():

    ROWS = 50
    COLUMNS = 50

    dx = 0.1
    dy = 0.1
    dz = 0.1

    probes = [Probe("Probe_1", 15, 10, "11")]
    # probes = []
    world_data = GridSpec(
        rows=ROWS,
        columns=COLUMNS,
        probes=probes,
        color_gradient=ColorScheme.magma,
    )

    grid = Grid(world_data)
    solver = SteadyStateSolver(convergence_threshold=0.05, cell_dimensions=[dx, dy, dz])

    # ==============================================================================
    #                           Add Cells
    # ==============================================================================
    grid.add_cell(1, 1, ROWS, COLUMNS, 0.0, aluminum)  # Fill Grid

    # grid.add_cell(
    #     19, 19, ROWS - 19, COLUMNS - 19, 0.0, stone_fiber_insulator
    # )  # Steel Center
    # grid.add_cell(
    #     20, 20, ROWS - 20, COLUMNS - 20, 100.0, steel, q_dot=0
    # )  # Steel Center

    # Diagonal
    grid.add_cell(
        1, COLUMNS, ROWS, COLUMNS, 100.0, aluminum, is_isothermal=True
    )  # R Wall
    grid.add_cell(1, 1, ROWS, 1, 0.0, aluminum, is_isothermal=True)  # L Wall
    grid.add_cell(ROWS, 1, ROWS, COLUMNS, 0.0, aluminum, is_isothermal=True)  # Up wall
    grid.add_cell(1, 1, 1, COLUMNS, 100.0, aluminum, is_isothermal=True)  # Down wall
    return grid, solver
