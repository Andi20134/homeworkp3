class Dog:
   
    animal = "Dog"

    
    def __init__(self, breed, colour):
        
        self.breed = breed
        self.colour = colour


dog1 = Dog("German Shepherd", "Black and Tan")


dog2 = Dog("Labrador", "Yellow")


print("Details of Dog 1:")
print(f"Animal type: {dog1.animal}")
print(f"Breed: {dog1.breed}")
print(f"Colour: {dog1.colour}")
print("-" * 20)


print("Details of Dog 2:")
print(f"Animal type: {dog2.animal}")
print(f"Breed: {dog2.breed}")
print(f"Colour: {dog2.colour}")