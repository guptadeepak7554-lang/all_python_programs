try:
    file=open("data.txt","r")
    print(file.read())
except FileNotFoundError:
    print("Error: The file you are trying to open does not exist.")