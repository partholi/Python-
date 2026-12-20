class Person:
    name = "rohan"
    age = 18
    pation = "boxer"

    def info(self):
        print(f"{self.name} is a {self.pation} with age {self.age}.")

a = Person()
b = Person()

b.name = "manish"
b.age = 23
b.pation = "bank maneger"


b.info()
a.info()

class Employee:
    def __init__(self , name , age):
        self.__name = name
        self.age = age

    def info(self , date):
        print(f"The employee joined the compley in {date} .His name is {self.__name} and age is {self.age}.")

c = Employee("rohan" , 19)
c.info(787)

print(dir(c))
print(c.__dict__)

x = [1,4,6]
print(dir(x))

print(help(c))

