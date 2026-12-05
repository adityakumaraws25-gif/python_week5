
# Task 4: Polymorphism

class Dog:
    def sound(self):
        print("Dog barks: Woof!")

class Cat:
    def sound(self):
        print("Cat meows: Meow!")

dog = Dog()
cat = Cat()

for animal in (dog, cat):
    animal.sound()
