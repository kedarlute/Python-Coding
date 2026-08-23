class Animal:
    def speak(self):
        return "Animal sound"

class Dog():
    def speak(self):
        return "Bark"

class Cat():
    def speak1(self):
        return "Meow"




#for pet in [Animal(), Dog(), Cat()]:
#    print(pet.speak()) # function overriding is achieved here, same function name but different implementation in different classes. This is called polymorphism in python.
# Output: Animal sound, Bark, Meow
