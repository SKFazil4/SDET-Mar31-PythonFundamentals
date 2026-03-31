class Vector:
    def __init__(self, v1, v2):
        self.v1 = v1
        self.v2 = v2

    def __add__(self, other):
        if isinstance(other, Vector):
            return Vector(self.v1 + other.v1, self.v2 + other.v2)
        return NotImplemented

    def __repr__(self):
        return f"Vector(x={self.v1}, y={self.v2})"

# Example usage
v1 = Vector(1, 2)
v2 = Vector(3, 4)

v3 = v1 + v2
print(v3)  # Output: Vector(x=4, y=6)