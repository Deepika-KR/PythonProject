class Dog:
    def sound(self):
        print("Dog Bark")

class Cat:
    def sound(self):
        print("Cat Meow")

def animal_sound(animal):
    animal.sound()

animal_sound(Dog())
animal_sound(Cat())

