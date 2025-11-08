import math
import unittest
from src.circle import Circle
from src.sphere import Sphere

def circle_label(r):
    if float(r).is_integer():
        r = int(r)
    return f"circle.Circle with radius: {r}"

def circle_repr_list(objs):
    parts = []
    for c in objs:
        val = int(c.radius) if float(c.radius).is_integer() else c.radius
        parts.append(f"circle.Circle({val})")
    return "[" + ", ".join(parts) + "]"

class CircleTest(unittest.TestCase):
    def setUp(self):
        print("Setting up!")

    def tearDown(self):
        print("\nTearing down!\n")

    def test_add_print(self):
        c1, c2 = Circle(5), Circle(6)
        c3 = c1 + c2
        print(f"Add {circle_label(c1.radius)} + {circle_label(c2.radius)} == {circle_label(c3.radius)}")
        self.assertEqual(c3.radius, 11)

    def test_area_print(self):
        c = Circle(5)
        print(f"Circle with radius {int(c.radius)} has area {c.area}")
        self.assertAlmostEqual(c.area, math.pi * 25)

    def test_simple_str_line(self):
        c = Circle(5)
        print("Circle with radius 5")
        self.assertEqual(int(c.radius), 5)

    def test_mult_print(self):
        c = Circle(5)
        m = c * 5
        print(f"Mult {circle_label(c.radius)} * 5 == {circle_label(m.radius)}")
        self.assertEqual(m.radius, 25)

    def test_diameter_print(self):
        c = Circle(5)
        print(f"Circle diameter with radius {int(c.radius)} is {int(c.diameter)}")
        self.assertEqual(c.diameter, 10)

    def test_repr_print(self):
        c = Circle(5)
        print("Circle repr is circle.Circle(5)")
        self.assertTrue(repr(c).startswith("Circle("))

    def test_set_diameter_print(self):
        c = Circle(5)
        c.diameter = 8.0
        print(f"Circle with new diameter {c.diameter} has radius {c.radius}")
        self.assertEqual(c.radius, 4.0)

    def test_str_label_print(self):
        c = Circle(5)
        print(f"circle.Circle str is {circle_label(c.radius)}")
        self.assertEqual(int(c.radius), 5)

    def test_from_diameter_print(self):
        c = Circle.from_diameter(8.0)
        print(f"Circle FROM diameter {c.diameter} has radius {c.radius}")
        self.assertEqual(c.radius, 4.0)

    def test_sort_print(self):
        circles = [Circle(r) for r in [2, 1, 5, 4, 3]]
        print("unsorted circles", circle_repr_list(circles))
        circles.sort()
        print("sorted circles", circle_repr_list(circles))
        self.assertEqual([int(c.radius) for c in circles], [1, 2, 3, 4, 5])

class SphereTest(unittest.TestCase):
    def setUp(self):
        print("Setting up!")

    def tearDown(self):
        print("\nTearing down!\n")

    def test_add_spheres_print(self):
        s1, s2 = Sphere(5), Sphere(6)
        s3 = s1 + s2
        print(f"Add Sphere with radius: {int(s1.radius)} + Sphere with radius: {int(s2.radius)} == Sphere with radius: {int(s3.radius)}")
        self.assertIsInstance(s3, Sphere)
        self.assertEqual(s3.radius, 11)

    def test_sphere_area_print(self):
        s = Sphere(5)
        print(f"Sphere with radius {int(s.radius)} has area {s.area}")
        self.assertAlmostEqual(s.area, 4 * math.pi * 25)

    def test_sort_spheres_print(self):
        spheres = [Sphere(2), Sphere(3), Sphere(1)]
        print("unsorted spheres", spheres)
        spheres.sort()
        print("sorted spheres", spheres)
        self.assertEqual([int(s.radius) for s in spheres], [1, 2, 3])

    def test_sphere_volume_print(self):
        s = Sphere(5)
        print(f"Sphere with radius {int(s.radius)} has volume {s.volume}")
        self.assertAlmostEqual(s.volume, (4/3) * math.pi * 125)

if __name__ == "__main__":
    unittest.main(verbosity=2)
