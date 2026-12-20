class Employee:
    def __init__(self ,name ,id):
        self.name = name
        self.id = id

    def show(self):
        print(f'name is {self.name} id is {self.id}')

class Intern(Employee):
    def __init__(self,name, id, duration):
        super().__init__(name, id)
        self.duration = duration

    def show(self):
        super().show()
        print(f"duration is {self.duration}")

employee = Employee("john",1)
employee.show()

intern = Intern("rohan" , 2 , "8 months")
intern.show()