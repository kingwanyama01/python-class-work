class Animal:
    def make_sound(self):
        pass

class Dog(Animal):
    def make_sound(self):
        print("Woof!")

class Cat(Animal):
    def make_sound(self):
        print("Meow!")

class Cow(Animal):
    def make_sound(self):
        print("Moo!")

first_dog = Dog()
first_cat = Cat()
first_cow = Cow()

first_dog.make_sound()
first_cat.make_sound()
first_cow.make_sound()


class Payment:
    def make_payment(self):
        pass

class MpesaPayment(Payment):
    def make_payment(self):
        print("Yes, I paying using mpesa API")

class PaypalPayment(Payment):
    def make_payment(self):
        print("Yes, I paying using paypal API")

class CardPayment(Payment):
    def make_payment(self):
        print("Yes, I paying using card API")


