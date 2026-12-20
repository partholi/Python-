class Foursides:
    def __init__(self , x , y ):
        self.x = x
        self.y = y

    def area(self):
        return self.x * self.y

class Sphere(Foursides):
    def __init__(self , radius):
        self.radius = radius
        super().__init__(radius , radius)

    def area(self):
        return 4* 3.15 * super().area()


square = Foursides(3,3)
print(square.area())

sphere = Sphere(5)
print(sphere.area())

print(square.area())