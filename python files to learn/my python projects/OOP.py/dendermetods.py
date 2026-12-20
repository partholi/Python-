class Employee:
    def __init__(self , name , id):
        self.name = name
        self.id = id
    
# in both repr and str you have to return it does not support print
    # the program will fall back to repr if it couldn't find the __str__ constracter in case of print(e)
    def __repr__(self):
        return f"Employee name = {self.name} , Employee id = {self.id}" 

    # can use this funtion as str and as print(e) 
    def __str__(self):
        return f"The name is {self.name} and the id is {self.id}"

    # call supports both return and print it makes the object callable
    def __call__(self):
        print(f"hi this class have methods like __str__ , __repr__ , __call__ , __init__")


e = Employee('rohan' , 1)
print(e)
print(str(e))
print(repr(e))
e()       