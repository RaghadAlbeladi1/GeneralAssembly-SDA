from __future__ import annotations
import math
from .circle import Circle

class Sphere(Circle):
    """Sphere subclass of Circle: adds volume and overrides area."""
    __slots__ = ()

    @property
    def volume(self) -> float:
        r = self.radius
        return (4.0 / 3.0) * math.pi * (r ** 3)

    @property  # type: ignore[override]
    def area(self) -> float:
        # surface area of a sphere
        r = self.radius
        return 4.0 * math.pi * (r ** 2)

    # make printing explicitly say Sphere (parent already does this via class name,
    # but we override per assignment requirement)
    def __repr__(self) -> str:
        return f"Sphere({self.radius:g})"

    def __str__(self) -> str:
        return f"Sphere with radius: {self.radius:.6f}"
