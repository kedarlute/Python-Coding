class Demo:
    def __init__(self):  # self is this pointer/reference - this is a constructor in python
        print("Inside Constructor") # init is called constructor in python
        self.no1 = 10
    

obj1 = Demo() # No need of "new" keyword and No class name at start   Vechile obj = new Vechile()
obj2 = Demo() # Two times constructor is called
obj3 = Demo() # Three times constructor is called
print(obj1.no1)  # Accessing variable using object reference
# Inside Constructor
# Inside Constructor


