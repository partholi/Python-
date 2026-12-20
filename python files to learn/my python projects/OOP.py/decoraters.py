def great(fx):
    def mfx():
        print('good morning')
        fx()
        print("thanx for using this program")

    return mfx


def greet(function):  # for function with argument
    def mofx(*args, **kwargs):
        print('good morning')
        print(function(*args, **kwargs))
        print("thanx for using this program")

    return mofx


@greet
def add(x, y):
    return x + y


@great
def hello():
    print("hello world")


add(6, 6)

# great(hello)()
hello()


class Maths:
    def __init__(self, num):
        self.num = num

    def addtonum(self, number):
        self.num += number

    @staticmethod  # by using static method you can define a function in a class that does not require you to define an object.
    def complexmath(x, y):
        print(x + y * x * y)


m = Maths(7)

m.addtonum(10)
print(m.num)

Maths.complexmath(6, 6)


class Employee:
    company = "apple"

    def __init__(self, name):
        self.name = name

    def show(self):
        print(f"name is {self.name} , company is {self.company}")

    @classmethod  # by using class method you can make changes in class variables.
    def changecompany(cls, new_company):  #you can give any argument in the place of self
        cls.company = new_company


emp = Employee("Rohan")
emp.show()
print(emp.company)
emp.changecompany("Google")
emp.show()
print(emp.company)


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show(self):
        print(f"name is {self.name} , age is {self.age}")

    @classmethod
    def sortstring(self, string):
        return self(string.split("-")[0], int(string.split("-")[1]))


p1 = Person("rohan", 19)
p1.show()

string = "manish - 23"
p2 = Person.sortstring(string)
p2.show()



