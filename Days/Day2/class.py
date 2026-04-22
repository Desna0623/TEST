num = 20 
print(type(num))

def my_function():
    print("Hello from a function")  
my_function()   

class MyClass:
    x = 5
p1 = MyClass()
print(p1.x)                 

# base class

class vehicle:
    def  vehicle_info(self):
        print("Inside vehicle class")

    # child class
class car(vehicle):
    def car_info(self):
        print("inside car class")

# create object of car 

c1 = car()
# Access vehicles info using car object
c1.vehicle_info()
c1.car_info()
class person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."
    
    def __repr__(self):
        return f"Person(name='{self.name!r}', age={self.age!r})"
    
p1 = person("Desna", 19)
p2 = person("Niranjan", 20)
print(p1) #person name and age
print(p1.greet()) #hi IM Desna and I am 19 years old
print(p2.name, p2.age)  
