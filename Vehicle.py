class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def start_engine(self):
        print(f"The {self.brand} {self.model}'s engine starts with a generic key turn.")

    def show_info(self):
        print(f"Vehicle: {self.brand} {self.model}")


class Car(Vehicle):
    def __init__(self, brand, model, seats):
        super().__init__(brand, model)
        self.seats = seats


    def start_engine(self):
        super().start_engine()
        print(f"The car's air conditioning and radio are also turned on automatically. ({self.seats} seats)")


class ElectricScooter(Vehicle):
    def __init__(self, brand, model, battery_level):
        super().__init__(brand, model)
        self.battery_level = battery_level


    def start_engine(self):
        if self.battery_level > 20:
            print(f"The {self.brand} {self.model} powers on silently. Battery at {self.battery_level}%.")
        else:
            print(f"Battery too low to start the {self.brand} {self.model}. Please charge it.")


v1 = Car("Toyota", "Camry", 5)
v2 = ElectricScooter("Xiaomi", "Mi Electric", 85)
vehicles = [v1,v2]

print("=== Starting All Vehicles ===")
for v in vehicles:
    v.show_info()
    v.start_engine()
    print("-" * 45)

