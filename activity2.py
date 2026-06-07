class Circle:
    
    def __init__(self, radius):
        self.radius = radius

    
    def area(self):
       
        return 3.14159 * (self.radius ** 2)

    
    def perimeter(self):
       
        return 2 * 3.14159 * self.radius





user_radius = float(input("Enter the radius of the circle: "))


my_circle = Circle(user_radius)


print(f"The area of the circle is: {my_circle.area():.2f}")
print(f"The perimeter of the circle is: {my_circle.perimeter():.2f}")