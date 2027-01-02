# A class is a blueprint for creating objects
class Car:
    # Constuctor
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    # instance method
    def display_details(self):
        print(f"{self.brand} {self.model} {self.year}")

# Creating objects
car1 = Car("Toyota", "Etios", "2018")
car2 = Car("Honda", "City", "2015")
car3 = Car("Hyundai", "i10", "2019")

car1.display_details()
car2.display_details()
car3.display_details()

print(f"Type car1: {type(car1)}")
print(f"car1 is car2: {car1 is car2}")
print(f"Isinstance of Car: {isinstance(car1, Car)}")
