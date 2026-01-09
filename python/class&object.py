class student:
    def info(self):
         print("this is a student class")
    def add(self):
         a=5
         print(a)
         
s1=student()
s1.info() 
s1.add() 
 
#cunstructor class

class student:
     def __init__(self,name,mark):
          self.name=name
          self.mark=mark
     def display(self):
          print("name:",self.name)
          print("mark:",self.mark)

S1 = student("AMIT",85)
S2 = student("RIYA",95)
s3=student("Gudiya",)
         
S1.display()
S2.display()
    