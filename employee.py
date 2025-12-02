class person:
    def __init__(self,name,ID):
        self.name=name
        self.ID=ID
    def display(self):
        print("Name:",self.name,"ID:",self.ID)

class employee(person):
    def __init__(self,name,ID,salary,post):
        self.salary=salary
        self.post=post
        super().__init__(name,ID)
    def display1 (self):
        print("salary:",self.salary,"post:",self.post)

emp1=employee("john",19875,500000000,"senior manager")
emp1.display()
emp1.display1()