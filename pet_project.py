class Cat:
    species = "mammal"

    def _init_(self, name, age):
        self.name = name
        self.age = age

class Dog:
    species = "mammal"

    def _init_(self, name, age):
        self.name = name
        self.age = age

class Parrot:
    species = "bird"

    def _init_(self, name, age):
        self.name = name
        self.age = age



pet1 = Cat("Yako", 10)
pet2 = Dog("Dingo", 10)
pet3 = Parrot("Kiki", 19)

print ("Yako is a {}". format(pet1.species))
print ("Dingo is also a {}". format(pet2.species))
print ("Kiki isn't a {}, she is a {}"). format(pet3.species)

print ("{} is {} years old". format(pet1.name, pet1.age))
print ("{} is also {} years old". format(pet2.name, pet2.age))
print ("{} is {} years old". format(pet3.name, pet3.age))