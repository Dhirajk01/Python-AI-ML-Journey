class Car():
    @staticmethod
    def start():
        print("car is starting....")

class ToyotaCar(Car):
    @staticmethod
    def stop():
        print("break is applying....")

car1 = ToyotaCar()
car1.stop()
car1.start()


# Question
class Circle:
    def __init__(self,radius):
        self.radius = radius 

    def Area(self):
        print("Area of Circle is =",22/7*self.radius**2)    

    def Perimeter(self):
        print("Perimeter is =",2*22/7*self.radius)

c1 = Circle(21)
c1.Area()
c1.Perimeter()


#Question
class Employee:
    def __init__(self, role,dept,sal):
        self.role = role
        self.dept = dept
        self.sal = sal

    def showDetails(self):
        print("role is : ",self.role) 
        print("dept is : ",self.dept)
        print("salar is : ",self.sal)

class Engineer(Employee):
    def __init__(self,name,age):
        self.name = name
        self.age = age
        super().__init__("Engineer","IT",80000)

eng1 = Engineer("Dhiraj",24)
eng1.showDetails()

#Question
class Order:
    def __init__(self,item,price):
        self.item = item
        self.price = price

    def __gt__(self,ord2):
        return self.price > ord2.price

ord1 = Order("Chips",20)
ord2 = Order("Tea",15)

print(ord1 > ord2)
