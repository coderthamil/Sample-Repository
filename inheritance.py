#inheritance

class Vehicle:
     def displayvehicle(self):
          print("vehicle is a moving machine")

class Car(Vehicle):
     def displayCar(self):
          print("Car is a 4 wheeler")

c=Car()
c.displayCar()
c.displayvehicle()
