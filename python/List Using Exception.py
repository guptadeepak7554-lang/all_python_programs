student={"101":"deepak","102":"Gudiya","103":"shivam"}
try:
    sid=input("enter student Id: ")
    print("student name:",student[sid])
except KeyError:
    print("error:student id is not found")

cricketers={"7":"DHONI","18":"KOHLI","45":"ROHIT"}
try:
    cid=input("enter a jursy number")
    print("cricketers name:",cricketers[cid])
except KeyError:
    print("error:not found")    

player={"batsman":"Deepak","Allrounder":"krishna","baller":"Arbaz"}
try:
    hsc=input("Enter A specility")
    print("player:",player[hsc])
except KeyError:
    print("error:not found")
    


