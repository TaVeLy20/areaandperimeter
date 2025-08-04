class circle:
    def __init__(self,radius):
        self.radius = radius
    
    def areacalc(self):
        area = 3.14159265*self.radius**2
        return area
    
    def pericalc(self):
        perimeter = 3.14159265*self.radius*2
        return perimeter

radius = int(input("enter in the radius of your circle: "))
calculator = circle(radius)

print("area of your circle ≈ "+str(calculator.areacalc()))
print("perimeter/circumference of your circle ≈ "+str(calculator.pericalc()))