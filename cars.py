
class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year
    def describe(self):
        print(f"{self.brand}, {self.year}")
    def age(self, current_year):
        return current_year - self.year
cars = [Car("Toyota", 2015), Car("BMW", 2020), Car("Suzuki", 2007), Car("Mercedes", 2024)]
count = 0
for car in cars:
    print(f"{car.brand}, лет: {car.year}: {car.age(2026)}")
    if car.age(2026) > 5:
        count = count + 1
print(count)
# print(f"{car1.brand}, {car1.year}")
# print(f"{car2.brand}, {car2.year}")
# car2.year = 2021
# print(f"{car1.brand}, {car1.year}")
# print(f"{car2.brand}, {car2.year}")

# car1.describe()
# print(car1.age(2026))
# print(car2.age(2026))