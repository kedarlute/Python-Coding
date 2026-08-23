class Marvellous:
    No1 = 11 # Class Variable - acts like static variables
    No2 = 12

    def __init__(self):  # self is this pointer/reference
        print("Inside Constructor") # init is called constructor in python
        self.Value1=21   # self. is mandatory to intialise variable
        self.Value2=51   # Instance Variable
    
print(Marvellous.No1)
print(Marvellous.No2)

mobj1 = Marvellous() # Object /Instance Creation
mobj2 = Marvellous()
mobj3 = Marvellous()

print(mobj1.Value1)
print(mobj2.Value1)
print("End of application")

# 11
# 12
# Inside Constructor
# Inside Constructor
# Inside Constructor
# 21
# 21
# End of application

