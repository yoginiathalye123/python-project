#method overloading
class Animal:
    def speak(speak):
        print("animal speaks")

class Dog:
    def speak(self):
        print("dog speaks")

animal = [Animal(), Dog()]

for animal in animal:
    animal.speak()