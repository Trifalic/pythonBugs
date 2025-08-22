class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

def main():
    rect = Rectangle(5, 10)
    print("Area:", rect.area())
    print("Perimeter:", rect.perimeter())

if __name__ == "__main__":
    main()
    
#Wanted output:
# Area: 50
# Perimeter: 30