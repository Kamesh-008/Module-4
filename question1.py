import math

class cse:
    def mech(self, r):
        area = math.pi * (r ** 2)
        return area

# Get user input
radius = float(input("Enter the radius of the circle: "))

# Create an object of the class and call the method
obj = cse()
result = obj.mech(radius)

print(f"The area of the circle is: {result:.2f}")