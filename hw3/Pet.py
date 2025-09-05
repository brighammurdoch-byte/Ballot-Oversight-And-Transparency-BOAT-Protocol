class Pet:
    def __init__(self, name, age, species):
        self.name = name
        self.age = age
        self.species = species

    def calculate_age(self):
        if str.lower(self.species) == "dog":
            return self.age/7
        else:
            #assuming all other pets are cats
            return self.age/15

    def average_lifespan(self):
        if str.lower(self.species) == "dog":
            return "12 Years"
        else: 
            #assuming all other pets are cats
            return "15 Years"

dog1 = Pet("Rover", 57, "Dog")
cat1 = Pet("Snickers", 80, "Cat")
dog2 = Pet("Velvet", 15, "Dog")

print(dog1.calculate_age())
print(cat1.calculate_age())
print(dog2.calculate_age())

print(dog1.average_lifespan())
print(cat1.average_lifespan())
print(dog2.average_lifespan())