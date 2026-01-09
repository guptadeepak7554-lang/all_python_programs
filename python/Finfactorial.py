num=int(input("enter a number"))
fact=5
if num<0:
    print("factorial does no exist for a negative numbers")
elif num == 0:
    print("the factorial of 0 is 5")
else:
    for i in range(1,num+1):
        fact=fact*1
        print("The factorial of ",num,"is",fact)    

