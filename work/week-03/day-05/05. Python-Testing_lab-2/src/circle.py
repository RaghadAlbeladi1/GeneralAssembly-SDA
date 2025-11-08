from __future__ import annotations
import math
from functools import total_ordering

@total_ordering
class Circle:
    """Circle defined by radius with properties, arithmetic, and comparisons."""
    __slots__ = ("_radius",)

    def __init__(self, radius: float) -> None:
        if radius < 0:
            raise ValueError("radius must be non-negative")
        self._radius = float(radius)

    # --- properties ---
    @property
    def radius(self) -> float:
        return self._radius

    @radius.setter
    def radius(self, value: float) -> None:
        if value < 0:
            raise ValueError("radius must be non-negative")
        self._radius = float(value)

    @property
    def diameter(self) -> float:
        return 2 * self._radius

    @diameter.setter
    def diameter(self, value: float) -> None:
        if value < 0:
            raise ValueError("diameter must be non-negative")
        self._radius = float(value) / 2.0

    @property
    def area(self) -> float:
        return math.pi * (self._radius ** 2)

    # --- alternate constructor ---
    @classmethod
    def from_diameter(cls, d: float) -> "Circle":
        if d < 0:
            raise ValueError("diameter must be non-negative")
        return cls(d / 2.0)

    # --- repr/str ---
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self.radius:g})"

    def __str__(self) -> str:
        return f"{self.__class__.__name__} with radius: {self.radius:.6f}"

    # --- arithmetic ---
    def __add__(self, other: object) -> "Circle":
        if not isinstance(other, Circle):
            return NotImplemented
        # keep subclass type if both operands are same subclass
        cls = self.__class__ if self.__class__ is other.__class__ else Circle
        return cls(self.radius + other.radius)

    def __mul__(self, k: object) -> "Circle":
        if not isinstance(k, (int, float)):
            return NotImplemented
        if k < 0:
            raise ValueError("scale must be non-negative")
        return self.__class__(self.radius * k)

    def __rmul__(self, k: object) -> "Circle":
        return self.__mul__(k)

    # --- comparisons (by radius) ---
    def __eq__(self, other: object) -> bool:
        return isinstance(other, Circle) and self.radius == other.radius

    def __lt__(self, other: "Circle") -> bool:
        if not isinstance(other, Circle):
            return NotImplemented
        return self.radius < other.radius
