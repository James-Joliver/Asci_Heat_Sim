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
class GridSpec:
    rows: int
    columns: int
    probes: list[Probe] | None = None
    is_transient: bool = False
    dx: float = 1
    dy: float = 1
    dz: float = 1
    convergence_threshold: float = 0.05
    dt: float | None = None
