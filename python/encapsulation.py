class employee:
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary
    def show__salary(self):
        print("salary:",self.__salary)
emp=employee("Deepak",85000)
print(emp.name)
emp.show__salary()
