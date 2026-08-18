def myfunc(f):
    def wrapper():
        print("Hii I am starting the function")
        f()
        print("Hii This is end of the function")
    return wrapper    

@wrapper
def wish():
    print("The System is started Now")


wish()
