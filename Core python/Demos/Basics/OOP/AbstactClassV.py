from abc import ABC,abstractmethod
class vehicle(ABC):
    def __init__(self,brand,color):
        self.brand = brand
        self.color = color
    def __str__(self):
        return f'Name={self.brand} Color={self.color}'
    @abstractmethod
    def brake(self):
        pass
class Car(vehicle):
    def __init__(self,brand,color,sunroof):
        super().__init__(brand,color)
        self.issunroof = sunroof
    def __str__(self):
        return super().__str__() + f' Sunroof={self.issunroof}'
    def brake(self):
        print("drump Car Brake")

c1 = Car("BMW","Black","yes")
c1.brake()
print(c1)