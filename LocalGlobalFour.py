no = 5  # Global Variable 

def Display():
    global no  # extern keyword in java; used no from outside global and make changes in it
    PI = 3.14  # Local Variable -- Local variable will be used in this function same name as global variable
    ticket = 5
    print("From Display : ", no) # 21

print("Before :", no)    # 11
Display()
print("After :", no)  # 21 as now due to "global" keyword we updated var to global
