class Guest:
    def __init__(self,name,gender,room_type,bill_amount):
        self.name = name
        self.gender = gender
        self.room_type = room_type
        self.bill_amount = bill_amount
    def apply_discount(self, discount_percentage):
        discount = self.bill_amount * (discount_percentage / 100)
        self.bill_amount -= discount
        return self.bill_amount

    def add_extra_charge(self, extra_amount):
        self.bill_amount += extra_amount
class VIPGuest(Guest):
    def __init__(self,name, gender, room_type, bill_amount):
        super().__init__(name, gender, room_type, bill_amount )

    def apply_vip_discount(self):
        return self.apply_discount(20)

    Guest1 = Guest("John","Male","standard",20000)
    print(Guest1.name)
    print(Guest1.gender)
    print(Guest1.room_type)
    print(Guest1.bill_amount)
    print(Guest1.apply_discount(20))


