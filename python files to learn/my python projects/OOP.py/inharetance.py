# In inharetance a class inharets all the properties of the other class



class Employee:
    def __init__(self , name , id):
        self.name = name
        self.id = id

    def show_details(self):
        print(f"The name of the employee is {self.name } and his id is {self.id}.")

class Programer(Employee):  #  this is singel level inharetance
    def languages(self):
        print("The defalt language is python")
    


e1 = Employee("rohan" , 4000)
e1.show_details()

e2 = Programer("manish", 6768)
e2.languages()
e2.show_details()

class Worker:
    def __init__(self , name ):
        self.name = name


    def show(self):
        print(f"the name is {self.name} ")

class Bodybilder:
    def __init__(self , age):
        self.age = age

    def show(self):
        print(f"the age is {self.age}")


class Strugaler( Bodybilder ,Worker ): # this is called multiple inharetence because it has multiple parent classes
    def __init__(self , name , age):
        self.name = name
        self.age = age

    # def show(self):
    #     print(f"the wage is {self.wage}")


p1 = Strugaler( "rohan",19)

p1.show()

class Animal:
    def __init__(self , name , species):
        self.name = name
        self.species = species

    def show_details(self):
        print(f"the name is {self.name} and the species is {self.species}")

class Dog(Animal):
    def __init__(self , name , bread):
        Animal.__init__(self ,name , "dog")
        self.bread = bread

    def show_details(self):
        Animal.show_details(self)
        print(f"the bread is {self.bread}")

class Pamilean(Dog):  # this is call multi level inharetence .
    def __init__(self , name , colour):
        Dog.__init__(self , name , "pamilean")
        self.colour = colour

    def show_details(self):
        Dog.show_details(self)
        print(f'the colour is {self.colour}')

pet = Pamilean("sharu" , "brown")
pet.show_details()



class Baseclass:
    def __init__(self):
        print("Baseclass constructor")

class D1(Baseclass):
    def __init__(self):
        print("D1 constructor")

class D2(Baseclass):
    def __init__(self):
        print("D2 constructor")
        Baseclass.__init__(self)

class M1(D1 , D2):
    def __init__(self):
        Baseclass.__init__(self)
        D1.__init__(self)
        D2.__init__(self)
        print("M1 constructor")


multi = M1()
defen = D2()






