class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.energy = 5

    def bark(self):
        print(f"{self.name} says: Woof!")

    def play(self):
        self.energy -= 2
        print(f"{self.name} played. Energy is now {self.energy}")

    def sleep(self):
        self.energy = 10
        print(f"{self.name} slept well. Energy is now {self.energy}")


bruno = Dog("Bruno", 3)
luna = Dog("Luna", 5)

bruno.bark()
luna.bark()
bruno.play()
luna.play()
bruno.sleep()
luna.sleep()
print(luna.energy)
