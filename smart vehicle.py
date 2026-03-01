
class Vehicle:
    def __init__(self, brand, speed, fuel_type):
        self.brand = brand
        self.speed = speed
        self.fuel_type = fuel_type

    def display_info(self):
        print("\nVehicle Details:")
        print("Brand:", self.brand)
        print("Speed:", self.speed, "km/h")
        print("Fuel Type:", self.fuel_type)



class Car(Vehicle):
    def __init__(self, brand, speed, fuel_type, number_of_doors):
        super().__init__(brand, speed, fuel_type)
        self.number_of_doors = number_of_doors

    def display_info(self):
        super().display_info()
        print("Number of Doors:", self.number_of_doors)



class Bike(Vehicle):
    def __init__(self, brand, speed, fuel_type, engine_capacity):
        super().__init__(brand, speed, fuel_type)
        self.engine_capacity = engine_capacity

    def display_info(self):
        super().display_info()
        print("Engine Capacity:", self.engine_capacity, "cc")




print("Smart Vehicle Management System")
print("1. Car")
print("2. Bike")

choice = int(input("Enter your choice (1 or 2): "))

brand = input("Enter Brand: ")
speed = int(input("Enter Speed (km/h): "))
fuel_type = input("Enter Fuel Type: ")

if choice == 1:
    doors = int(input("Enter Number of Doors: "))
    vehicle = Car(brand, speed, fuel_type, doors)

elif choice == 2:
    capacity = int(input("Enter Engine Capacity (cc): "))
    vehicle = Bike(brand, speed, fuel_type, capacity)

else:
    print("Invalid Choice!")
    exit()

vehicle.display_info()