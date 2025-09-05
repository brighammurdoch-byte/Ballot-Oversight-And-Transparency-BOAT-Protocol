class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        return self.length * self.width

myRectangle = Rectangle(5, 3)
print(myRectangle.calculate_area)