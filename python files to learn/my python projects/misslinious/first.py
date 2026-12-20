class Animal:
    def __init__(self , name):
        self.name = name

    def sound(self):
        print("the animal is making a sound")

class Cat(Animal):
    def sound(self):
        print('The cat says meow')

dog = Animal("dog")
dog.sound()

cat = Cat("cat")
cat.sound()
