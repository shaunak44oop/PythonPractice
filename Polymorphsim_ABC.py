
#ABSTRACT
#METHODS


from abc import ABC, abstractmethod


class Vehicle(ABC):
    def __init__(self, make, model, colour):
        self.make=make
        self.model=model
        self.colour=colour
    @abstractmethod
    def start(self):
        pass
    @abstractmethod
    def stop(self):
        pass
class Car(Vehicle):
    def __init__(self, make, model, colour):
        super().__init__(make, model, colour)
    def start(self):
        print("The car is starting")
    def stop(self):
        print("The car has stopped")
class Truck(Vehicle):
    def __init__(self, make, model, colour):
        super().__init__(make, model, colour)
    def start(self):
        print("The truck is starting")
    def stop(self):
        print("The truck has stopped")
if __name__=="__main__":
    vehicles=[Car("Ford", "GT", "Blue"), Truck("Volvo", "1872", "Red")]
    for vehicle in vehicles:
        vehicle.start()
        vehicle.stop()

