try:
    raise RuntimeError("something went wrong!")
except RuntimeError as c:
    print("runtime error:",c)