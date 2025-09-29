class Car:
    def __init__ (self, make, model, year, mileage, original_price):
        self.make = make
        self.model = model
        self.year = year
        self.mileage = mileage
        self.original_price = original_price

    def calc_curr_value(self, current_year):
        age = current_year - self.year
        return self.original_price * .94 ** age

    def __str__(self):
        return self.make + " " + self.model + " " + str(self.year) + " " + str(self.mileage)

brigs_car = Car("Toyota", "Sienna", 2006, 200000, 2200)

print(brigs_car)

class AntiqueCar(Car):
    def calc_curr_value(self, current_year):
        age = current_year - self.year
        return self.original_price * (1.03 ** age)

calebs_car = AntiqueCar("Subaru", "Forester", 2011, 106000, 25000)
print(calebs_car)
print(calebs_car.calc_curr_value(2025))

gregs_car = AntiqueCar("Cadillac", "Coupe DeVille", 1978, 150000, 15000)
print(gregs_car)
print(gregs_car.calc_curr_value(2025))


car_lot = [brigs_car, calebs_car, gregs_car]
lot_price = 0
for i in car_lot:
    print(i)
    lot_price = lot_price + i.calc_curr_value(2025)
print(lot_price)