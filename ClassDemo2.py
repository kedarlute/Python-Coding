class Demo:
    def __init__(self):  # self is this pointer/reference
        print("Inside Constructor") # init is called constructor in python
    
    def __del__(self):
        print("Inside Destructor") # del is called destructor in python
    
obj1 = Demo() # No need of "new" keyword
obj2 = Demo() # Two times constructor is called

print("End of application")

# Inside Constructor
# Inside Constructor
# Inside Destructor
# Inside Destructor


