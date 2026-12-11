#  multiple inheritance = inheritance from more than one parent class
#                        C(A,B)

#  multi-level inheritance = inherit from a parent which inherits from another parent
#                          C(B) <- B(A)  <- A

class Animal:
    def __init__(self,name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")

class Prey(Animal):
    def flee(self):
        print(f"{self.name} is fleeing")

class Preditor(Animal):
    def hunt(self):
        print(f"{self.name} is hunting")

class Rabbit(Prey):
    pass
class Lion(Preditor):
    pass
class Fish(Prey, Preditor):
    pass

rabbit = Rabbit("Hart")
lion = Lion("Simba")
fish = Fish("Nemo")

fish.eat()