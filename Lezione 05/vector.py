class Vector:    
    def __init__(self, *initializer):
        if len(initializer) == 1 and isinstance(initializer[0], (list, tuple, set)):
            self.__data = list(initializer[0])
        elif all(isinstance(x, (int, float)) for x in initializer):
            self.__data = list(initializer)
        else:
            raise TypeError("Expected numbers or a single list/tuple/set of numbers")

    def __str__(self):
        return "{" + f"{self.__data.__str__().replace("[", "").replace("]","")}" + "}"

    def __repr__(self):
        return f"Vector({self.__data})"

    def __len__(self):
        return len(self.__data) 

    def __add__(self, other):  
        if isinstance(other, Vector):
            if len(self.__data) != len(other.__data):
                raise ValueError("Vectors must have the same length for addition")
            #return Vector([self.__data[i] + other.__data[i] for i in range(len(self.__data))])
            
            # for i in range(len(self.__data)):
            #     self.__data[i] + other.__data[i] 
            
            # for i, e in enumerate(self.__data):
            #     e + other.__data[i]

            # [e1 + e2 for e1, e2 in zip(self.__data, other.__data)]
                
            return Vector([a + b for a, b in zip(self.__data, other.__data)])
        elif isinstance(other, (int, float)):
            # ret = []
            # for e in self.__data:
            #     ret += [e + other]  
            return Vector([a + other for a in self.__data])
        else:
            return NotImplemented

    def __iadd__(self, other):
        result = self + other
        self.__data = result.__data
        return self

    def __radd__(self, other):
        return self + other

    # a = Vector(1, 2)
    # b = Vector(2, 3)
    # c = 5

    # a + 5
    # a.__add__(5)

    # 5 + a
    # # Int.__add__(5, a) # Non la trova
    # a.__radd__(5)
    # Vector.__radd__(a, 5) # a + 5

    # --- Subtraction ---
    def __sub__(self, other):
        if isinstance(other, Vector):
            if len(self.__data) != len(other.__data):
                raise ValueError("Vectors must have the same length for subtraction")
            return Vector([a - b for a, b in zip(self.__data, other.__data)])
        elif isinstance(other, (int, float)):
            return Vector([a - other for a in self.__data])
        else:
            return NotImplemented

    def __isub__(self, other):
        result = self - other
        self.__data = result.__data
        return self

    def __rsub__(self, other):
        # s - a  =>  vector where each element = s - a[i]
        return Vector([other - a for a in self.__data])

    # --- Multiplication ---
    def __mul__(self, other):
        if isinstance(other, Vector):
            # dot (inner) product -> scalar
            if len(self.__data) != len(other.__data):
                raise ValueError("Vectors must have the same length for dot product")
            return sum(a * b for a, b in zip(self.__data, other.__data))
        elif isinstance(other, (int, float)):
            return Vector([a * other for a in self.__data])
        else:
            return NotImplemented

    def __imul__(self, other):
        result = self * other
        self.__data = result.__data
        return self

    def __rmul__(self, other):
        return self * other

    # --- Division ---
    def __truediv__(self, other):
        return Vector([a / other for a in self.__data])

    def __itruediv__(self, other):
        result = self / other
        self.__data = result.__data
        return self

    def __rtruediv__(self, other):
        # s / a  =>  vector where each element = s / a[i]
        return Vector([other / a for a in self.__data])

    def __floordiv__(self, other):
        return Vector([a // other for a in self.__data])

    def __ifloordiv__(self, other):
        result = self // other
        self.__data = result.__data
        return self

    def __rfloordiv__(self, other):
        return Vector([other // a for a in self.__data])

    # --- Negation ---
    def __neg__(self):
        return Vector([-a for a in self.__data])

    # --- Indexing ---
    def __getitem__(self, index):
        result = self.__data[index]
        if isinstance(result, list):
            return Vector(result)
        return result

    def __setitem__(self, index, value):
        if isinstance(index, slice) and isinstance(value, (list, Vector)):
            self.__data[index] = value.__data if isinstance(value, Vector) else value
        elif isinstance(index, int) and isinstance(value, (int, float)):
            self.__data[index] = value
        else:
            raise TypeError("Index must be int or slice, value must be a number or Vector/list for slices")


mylist = [1, 2, 3, 4]
v = mylist.__repr__()

print(v0 := Vector(1))
print(v1 := Vector(1, 2, 3, 4, 5, 6, 7))
print(v1 := Vector(1, 2, 3, "4", 5, 6, 7))
print(v2 := Vector([1, 2, 3, 4, 5, 6, 7]))
print(v3 := Vector({1, 2, 3, 4, 5, 6, 7}))
print(v4 := Vector((1, 2, 3, 4, 5, 6, 7)))

# addition
print(v1 + v2)       # vector + vector
print(v1 + 1)        # vector + scalar
print(1 + v2)        # scalar + vector  (__radd__)

# subtraction
print(v1 - v2)       # vector - vector
print(v1 - 1)        # vector - scalar
print(10 - v1)       # scalar - vector  (__rsub__)

# dot product / scalar multiplication
print(v1 * v2)       # dot product -> scalar
print(v1 * 2)        # vector * scalar
print(2 * v1)        # scalar * vector  (__rmul__)

# division
print(v1 / 2)        # vector / scalar
print(10 / v1)       # scalar / vector  (__rtruediv__)
print(v1 // 2)       # floor division
print(10 // v1)      # scalar // vector (__rfloordiv__)

# negation
print(-v1)

# indexing / slicing
# print(v1[0])         # single element
# print(v1[1:4])       # slice -> Vector

# in-place
a = Vector(1, 2, 3)
b = Vector(4, 5, 6)
a += b;  print(a)
a -= b;  print(a)
a *= 2;  print(a)
a /= 2;  print(a)
a //= 2; print(a)

# len
print(len(v1))


# l1 = [1, 2, 3, 4, 5, 6]
# it = iter(l1)
# val = next(it)
# val = next(it)
