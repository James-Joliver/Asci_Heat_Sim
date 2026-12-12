from dataclasses import dataclass


@dataclass
class Probe:
    name: str
    row: int
    column: int
    visual: str = "@@"  # Make sure this is two characters to maintain propper spacing


@dataclass
class Material:
    name: str
    thermal_conductivity: float | None = None
    heat_capacity: float | None = None
    density: float | None = None
    is_convection: bool = False
    convection_coef: float | None = None


@dataclass
class ColorScheme:
    magma = (53, 89, 125, 166, 202, 208, 214, 220, 226, 229)
    rainbow = (201, 129, 21, 51, 46, 154, 226, 208, 196)
    heat = (229, 227, 226, 220, 214, 208, 202, 196)
    viridis = (53, 60, 31, 37, 71, 112, 154, 190)
    brewer_ylgnbu = (17, 19, 32, 79, 122, 157, 193, 229)


@dataclass
class GridSpec:
    rows: int
    columns: int
    probes: list[Probe] | None = None
    color_gradient: tuple = ColorScheme.magma
    dx: float = 1
    dy: float = 1
    dz: float = 1
