#def CheckEven(No):
#    return (No % 2 == 0) #Reminder is 0

ret = lambda No : (No % 2 == 0)    # TypeError: 'bool' object is not callable
          
#Substraction = lambda A,B : A - B
#TicketPrice = lambda Age: 100 if Age >= 18 else 50


def main():
    Value = int(input("Enter number : "))
    Ret = ret(Value)
    if (Ret == True):  #Reminder is 0
        print("Its is Even no")
    else:
        print(f"Its is Odd no {Ret}")
    

if __name__ == "__main__":
    main()


#1. Return Function - CheckEven 
# 2. =
# 3. lambda is keyword to create anonymous function
# 4. Parameter what you are passing to function
# 5.:
# 6. Expression what you want to return from function - formula 