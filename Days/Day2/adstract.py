from abc import ABC, abstractmethod 
class car(ABC):
    @abstractmethod
    def mileage(self):
        pass
class defender(car):
    def mileage(self):
      print("The mileage  is 7kmpl")

class diago(car):
     def mileage(self):
      print("The mileage is 13kmpl")

class pajero(car):
     def mileage(self):
      print("The mileage is 13kmpl")

d = defender()
d.mileage()  
i = diago()
i.mileage()
p= pajero()
p.mileage()