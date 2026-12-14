
# 2D Terminal Heat Transfer

## Running the Program

This is a Heat Transfer simulation that can generate visuals of two dimensional
steady state temperature distributions. It can simulate heat generation, multiple
different materials across the plate with varying thermal conductivity, and can
simulate very basic convective boundary conditions.

In order to run a scenario use the command

```shell
python run.py <scenario file>
```

The following scenarios are already available in scenarios/

- convection_boundaries
- insulated_heat_gen
- isothermal_boundaries
- multi_metal_plate

## Setting Up a Scenario

The basic structure of a scenario file is as follows:

```python
from materials import example_material # list all of the wanted materials
from sim_core import Grid, GridData, Probe, SteadyStateSolver

def setup() -> None:
 # Initialize Grid
ROWS = ___
COLUMNS = ___

dx = ___
dy = ___
dz = ___

probes = [Probe("ProbeName", row, column, is_visible),
          ...]

world_data = GridData(rows=ROWS, columns=COLUMNS, probes)
grid = Grid(world_data)
solver = SteadyStateSolver([dx, dy, dz])
# If transient is desired
# solver = TransientSolver(
#         steady_state_threshold=___,
#         cell_dimensions=[dx, dy, dz],
#         dt=___,
#         end_real_time=___ # Optional
# )

# Add Cells
grid.add_cell(row1, column1, row1, column1, T_0, example_material)

return grid, solver
```

### solver

All Solvers require:

- cell_dimensions
- convergence_threshold (optional)

The convergence_threshold is initialized to 1e-6, this means that the maximum
difference between updates of any of the cells normalized by the total
temperature difference must be less than 1e-6 in order to count as converged.

#### SteadyStateSolver

The steady state condition only requires the basic inputs listed above. This
will still show movement, but the speed at which the temperature moves has no
connection to reality.

#### TransientSolver

The transient solver requires the previously mentioned arguments as well as:

- dt
- steady_state_threshold
- end_real_time (optional)

dt is the amount of time between frames. For transience to work each frame is
recalculated until they converge, at which point it can move to the next frame.
Steady state is recognized when the threshold is met between frames instead of
between loops.

This case will still run much faster than reality, but it will display the real
time during the run.

The end_real_time parameter allows a user to stop the simulation at some given
real time. This is set in seconds.

### GridSpec

The GridSpec class is defined as:

```python
@dataclass
class GridData:
    rows: int
    columns: int
    probes: list[Probe] | None = None
    color_gradient: tuple = ColorScheme.magma
```

#### color_gradient

There are multiple defined gradients:

- magma
- rainbow
- heat
- viridis
- brewer_ylgnbu

Just make sure to import "ColorScheme" in the sim_core import and pull from there.

#### Probes

A probe is defined as follows:

```python
@dataclass
class Probe:
    name: str
    row: int
    column: int
    is_visible: bool

```

To use a probe in the scenario simply initialize one and place it in the probes
list.

### grid.add_cell

The add_cell method call is fully defined as:

```python
add_cell(
 row1, 
 column1, 
 row2, 
 column2, 
 T_0, 
 material, 
 q_dot=0.0, 
 is_isothermal=False,
 )
```

It is important to note that the usable cells range from 1 to the number of cells
that were initialized. So to fill the usable space with 100 degree aluminum You
would use:

```python
    grid.add_cell(1, 1, ROWS, COLUMNS, 100.0, aluminum)  # Fill Grid
```

The cells are placed in the order they were initialized in so just place cells on
top of each other as needed

#### Materials

A material is defined as follows:

```python
@dataclass
class Material:
    name: str
    thermal_conductivity: float | None = None
    heat_capacity: float | None = None
    density: float | None = None
    is_convection: bool = False
    convection_coef: float | None = None
```

You can easily define more in materials.py and reference in a scenario file as needed.
Heat capacity and density are only required for transient cases.
