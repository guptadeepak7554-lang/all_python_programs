#built in function
number=[11,15,20,25]
print(len(number))
print(min(number))
print(max(number))
print(sum(number))

#users define function
def great():
    print("welcome to python programming!")
    
great()

#function with parameter
def add(a,b):
    print("sum:",a+b)
add(9,8)

#function with return value
def square(num):
    return num*num
result=square(5)
print("square:",result)

#fuctions returning multiple value

def cal(a,b):
    add = a+b
    sub = a-b
    mul = a*b
     
    return add,sub,mul
x,y,z=cal(10,4)
print("addition:",x)
print("subtraction:",y)
print("subtraction:",z)





    