
class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year
    def describe(self):
        print(f"{self.brand}, {self.year}")
    def age(self, current_year):
        return current_year - self.year
    def isold(self, current_year):
        return self.age(current_year) > 5

cars = [Car("Toyota", 2015), Car("BMW", 2020), Car("Suzuki", 2007), Car("Mercedes", 2024)]
count = 0
for car in cars:
    print(f"{car.brand}, Year: {car.year}, Age: {car.age(2026)}")
    if car.isold(2026):
        count = count + 1
print(f"Amount of old cars is: {count}")
# print(f"{car1.brand}, {car1.year}")
# print(f"{car2.brand}, {car2.year}")
# car2.year = 2021
# print(f"{car1.brand}, {car1.year}")
# print(f"{car2.brand}, {car2.year}")

# car1.describe()
# print(car1.age(2026))
# print(car2.age(2026))