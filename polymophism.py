class Kenyan:
    def speak(self):
        print("I can speak")
class Maasai(Kenyan):
    def speak(self):
        print("I can speak Maasai")
class Turkana(Kenyan):
    def speak(self):
        print("I can speak Turkana")
kenyan1 = Kenyan()
kenyan1.speak()
maasai1 = Maasai()
maasai1.speak()
turkana1 = Turkana()
turkana1.speak()