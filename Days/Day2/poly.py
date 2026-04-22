x = 'hello world'
y  =['12','hi','20.00']
z= ('99.99','bye')
print(len(x))
print(len(y))           
print(len(z))                       
G= {'niru':20,'aleena':30,'alex':29,'desh':15}
print(len(G))

class Animal:
    def speak(self):
        print("Animal speaks")

class Dog(Animal):
    def speak(self):
        print("Dog barks")
class Cat(Animal):
    def speak(self):
        print("Cat meows")

a = Animal()
a.speak()  # Output: Animal speaks

d = Dog()
d.speak()  # Output: Dog barks
c = Cat()
c.speak()  # Output: Cat meows

class person:
    def __init__(self,name,age):
        self.name = name
        self.__age = age # Private property

p1 = person("Desna", 19)
print(p1.name)  # Output: Desna
print(p1._person__age)   # Output: 19