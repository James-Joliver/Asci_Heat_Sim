import importlib
import sys
from pathlib import Path
import time


def run_steady_state(grid, probes):
    DRAW_INTERVAL = 1 / 30
    start_time = time.perf_counter()
    last_draw = start_time
    try:
        while grid.is_converged == False:
            grid.update_grid()

            now = time.perf_counter()
            if now - last_draw >= DRAW_INTERVAL:
                grid.draw_grid(
                    [
                        f"max temperature: {grid.max_T:.2f}  /   min temperature: {grid.min_T:.2f}",
                    ],
                    probes,
                )
                last_draw = now

        final_time = time.perf_counter() - start_time
        grid.draw_grid(
            [
                f"max temperature: {grid.max_T:.2f}  /   min temperature: {grid.min_T:.2f}",
                f"Converged! ({(final_time):.3f}s run time)",
            ],
            probes,
        )
    except KeyboardInterrupt:
        print("\nStopped")


def run_transient(grid, probes):

    dt = grid.dt
    while True:  # grid.is_converged == False:
        while grid.step_complete == False:
            grid.update_grid(dt)
        dt += grid.dt
        grid.step_complete = False
        grid.draw_grid(
            [
                f"max temperature: {grid.max_T:.2f}  /   min temperature: {grid.min_T:.2f}",
            ],
            probes,
        )


def list_scenarios():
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
        grid, probes = module.setup()
    else:
        raise AttributeError(
            f"Scenario '{scenario_name}' must define a setup() function"
        )
    if grid.is_transient:
        run_transient(grid, probes)
    else:
        run_steady_state(grid, probes)


if __name__ == "__main__":
    main()
