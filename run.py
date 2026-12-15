import importlib
import sys
from pathlib import Path
import time
from sim_core import SteadyStateSolver, TransientSolver


# TODO: perhaps turn this into a class of sime kind. I don't love the structure that I have going on here.
def run_steady_state(grid, solver):
    """Run the steady state condition"""
    # Print 30 frames a second
    DRAW_INTERVAL = 1 / 30
    start_time = time.perf_counter()
    last_draw = start_time

    # Give each cell appropriate conductance
    solver.conductance_calc(grid)
    while solver.is_converged == False:
        solver.update_temps(grid)
        now = time.perf_counter()
        if now - last_draw >= DRAW_INTERVAL:
            grid.draw_grid(
                [
                    f"max temperature: {grid.max_T:.2f}  /   min temperature: {grid.min_T:.2f}",
                ],
            )
            last_draw = now

    # Run when converged
    final_time = time.perf_counter() - start_time
    grid.draw_grid(
        [
            f"max temperature: {grid.max_T:.2f}  /   min temperature: {grid.min_T:.2f}",
            f"Converged! ({(final_time):.3f}s run time)",
        ],
    )


def run_transient(grid, solver):
    solver.conductance_calc(grid)
    real_end_time = solver.real_end_time
    dt = solver.dt
    real_time = dt
    start_time = time.perf_counter()
    while solver.is_converged == False and (
        real_time <= real_end_time or real_end_time == -1
    ):
        while solver.step_complete == False:
            solver.update_grid(grid)

        # Run when converged
        grid.draw_grid(
            [
                f"max temperature: {grid.max_T:.2f}  /   min temperature: {grid.min_T:.2f}",
                f"real time: {real_time:.2f}s",
            ],
        )

        real_time += dt
        solver.step_complete = False

    # Run when steady_state
    final_time = time.perf_counter() - start_time
    if solver.is_converged:
        grid.draw_grid(
            [
                f"max temperature: {grid.max_T:.2f}  /   min temperature: {grid.min_T:.2f}",
                f"real time: {real_time:.2f}s",
                f"Converged! ({(final_time):.3f}s calculation time)",
            ],
        )
    else:
        grid.draw_grid(
            [
                f"max temperature: {grid.max_T:.2f}  /   min temperature: {grid.min_T:.2f}",
                f"real time: {real_time:.2f}s",
                f"run_ended! ({(final_time):.3f}s calculation time)",
            ],
        )


def list_scenarios():
    """Function to list all scenario files in the scenarios dir"""
    scenarios_dir = Path(__file__).resolve().parent / "scenarios"
    names = sorted(
        p.stem for p in scenarios_dir.glob("*.py") if not p.name.startswith("_")
    )
    if names:
        print("Available scenarios:", ", ".join(names))


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python run_sim.py <scenario_name>")
        list_scenarios()
        print("\033[?25h")
        sys.exit(1)

    raw_arg = sys.argv[1]
    scenario_name = raw_arg[:3] if raw_arg.endswith(".py") else raw_arg

    try:
        module = importlib.import_module(f"scenarios.{scenario_name}")
    except ModuleNotFoundError:
        print(f"{scenario_name} is not in the scenarios folder")
        list_scenarios()

        sys.exit(1)
    if hasattr(module, "setup"):
        grid, solver = module.setup()
    else:
        raise AttributeError(
            f"Scenario '{scenario_name}' must define a setup() function"
        )
    if isinstance(solver, TransientSolver):
        run_transient(grid, solver)
    elif isinstance(solver, SteadyStateSolver):
        run_steady_state(grid, solver)
    else:
        raise TypeError("solver is not a valid solver class")


if __name__ == "__main__":
    try:
        # prints to remove and return cursor
        print("\033[?25l")
        main()
        print("\033[?25h")
    except KeyboardInterrupt:
        print("\nProgram Ended")
        print("\033[?25h")
