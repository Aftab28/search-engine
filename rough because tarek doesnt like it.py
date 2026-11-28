class Animal:
    def sound(self):
        print("sound")

class Dog(Animal):
    def sound(self):
        print("bark")

class Cat(Animal):
    def sound(self):
        print("meow meow")

dog = Dog()
cat = Cat()

dog.sound()
cat.sound()

