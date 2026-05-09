from abc import ABC, abstractmethod

# Abstract Base Class
class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        """Abstract method; must be implemented by subclasses"""
        pass

    def fuel_info(self):
        """Concrete method; already implemented"""
        print("This vehicle uses fuel.")

# Subclass implementing the abstract method
class Car(Vehicle):
    def start_engine(self):
        print("Car engine started with a key.")

# my_vehicle = Vehicle()  # Raises TypeError: Cannot instantiate abstract class
my_car = Car()
my_car.start_engine()    # Output: Car engine started with a key.
my_car.fuel_info()       # Output: This vehicle uses fuel.