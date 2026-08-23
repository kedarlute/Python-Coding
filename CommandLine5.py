import sys  # system

if(len(sys.argv) <= 3):

    No1 = int(sys.argv[1]) # by default it takes Str so typecast to int
    No2 = int(sys.argv[2]) # IndexError: list index out of range
    Ans = No1 + No2
    print("Addition is : ", Ans) # Addition is :  1011
else:
    print("Invalid Number or arguments")    



