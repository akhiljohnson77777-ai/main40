class Dog:
    animal = "Dog"

    def __init__(self, breed, colour):
        self.breed = breed
        self.colour = colour

    def display(self):
        print(f"Animal: {Dog.animal}")
        print(f"Breed: {self.breed}")
        print(f"Colour: {self.colour}")
        print("----------------------------")

dog1 = Dog("Labrador", "White")
dog2 = Dog("Pomeranian", "White")

dog1.display()
dog2.display()