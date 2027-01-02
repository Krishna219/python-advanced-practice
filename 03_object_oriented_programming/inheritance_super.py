class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model


class ElectricCar(Vehicle):
    def __init__(self, brand, model, battery_capacity):
        super().__init__(brand, model)
        self.battery_capacity = battery_capacity

    def display(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Battery: {self.battery_capacity} kWh")


car = ElectricCar("Tesla", "Model 3", 60)
car.display()
