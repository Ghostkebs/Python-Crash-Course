#inheritance = Allows a class to inherit attributes and methods from another class
#               helps with code reusability and extensibility 
#               class Child(Parent)


class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")

    def sleep(self):
        print(f"{self.name} is sleeping.")


class Dog(Animal):
    def speak(self):
        print(f"{self.name} says Woof!")

class Cat(Animal):
    def speak(self):
        print(f"{self.name} says Meow!")

class Mouse(Animal):
    def speak(self):
        print(f"{self.name} says Squeak!")


dog = Dog("Scooby")
cat = Cat("Tom")
mouse = Mouse("Jerry")

mouse.speak()