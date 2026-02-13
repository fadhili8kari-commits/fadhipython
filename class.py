class Student:
    def __init__(self,name,gender,age,fee_paid,waiver_rate):
        self.name = name
        self.gender = gender
        self.age = age
        self.fee_paid = fee_paid
        self.waiver_rate = waiver_rate
    def calculate_balance(self):
        return 50000 - self.fee_paid

    def calculate_waiver(self,waiver_rate):
        return 50000 - (waiver_rate * 50000)

    def year_born(self):
        return 2026 - self.age
student1 = Student("John","Male",17,20000,0.3)
Student2 = Student("Jane","Female",17,29000,0.3)
Student3 = Student("Mike","Male",18,30000,0.3)
Student4 = Student("Anna","Female",18,35000,0.3)
Student5 = Student("Ester","Female",18,40000,0.3)
# print(Student2.gender)
# print(Student3.fee_paid)
# print(student1.calculate_balance())
print(Student3.calculate_waiver(0.3))
print(student1.year_born)


class car:
    def __init__(self,make,model,price):
        self.make = make
        self.model = model
        self.price = price
    def price_with_tax(self, tax_percentage):
        return self.price + (self.price * tax_percentage)
car1 = car("Mustang","CR-5",500000)
car2 = car("Ferari","Discovery",8000000)
car3 = car("Ford","4-wheeler",5600000)
print(car1.price_with_tax(0.5))
print(car2.price_with_tax(0.5))
print(car3.price_with_tax(0.5))











