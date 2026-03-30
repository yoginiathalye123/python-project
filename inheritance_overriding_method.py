#method overriding
class Animal:
    def speak(speak):
        print("animal speaks")

class Dog(Animal):
    def speak(self):
        print("dog speaks")

dog = Dog()
dog.speak()