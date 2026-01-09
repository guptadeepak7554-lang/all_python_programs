try:
    a=int(input("enter numerator:"))
    b=int(input("enter denominator:"))
    print("result:",a/b)
except ZeroDivisionError:
    print("error:cannot divide by zero!")

except ValueError:
    print("error:please enter a valid number!")

