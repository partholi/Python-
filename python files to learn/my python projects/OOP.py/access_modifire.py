class Employee:
    def __init__(self , name):
        self.__name = name
    


e1 = Employee("rohan") 
print(e1._Employee__name) 
# e1._Emplayee__name         
print(dir(e1))
print(e1.__dir__())