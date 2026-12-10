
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
from sim_core import Grid, GridSpec, Probe

def setup() -> None:
 # Initialize Grid
    ROWS = ___
    COLUMNS = ___
    world_data = GridSpec(rows=ROWS, columns=COLUMNS)
    grid = Grid(world_data)

    # Create Probes
    probes = []

    # Add Cells
    grid.add_cell(row1, column1, row1, column1, T_0, example_material)

    return grid, probes
```

### GridSpec

The GridSpec class is defined as:

```python
@dataclass
class GridSpec:
    rows: int
    columns: int
    dx: float = 1
    dy: float = 1
    dz: float = 1
    convergence_threshold: float = 0.05
```

the Grid object must be passed this object during initialization

#### grid.add_cell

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
    is_convection: bool = False
    convection_coef: float | None = None
```

You can easily define more in materials.py and reference in a scenario file as needed.

#### Probes

A probe is defined as follows:

```python
@dataclass
class Probe:
    name: str
    row: int
    column: int
    visual: str = "@@"
```

Ensure that every probe visual string has two characters in order to maintain
even spacing.

To use a probe in the scenario simply initialize one and place it in the probes
list.
