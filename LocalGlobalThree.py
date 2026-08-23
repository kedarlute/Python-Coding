no = 11  # Global Variable 

def Display():
    no = 21  #Local Variable -- Local variable will be used in this function same name as global variable

    # Trying to modify global var
    #no = no + 1  # UnboundLocalError: cannot access local variable 'no' where it is not associated with a value
    print("From Display : ", no)

print("Before :", no)    
Display()
print("After :", no) 
