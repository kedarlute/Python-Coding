
CheckEven = lambda No : (No % 2 == 0 )
       
def main():
    Value = int(input("Enter number : "))
    Ret = CheckEven(Value)  # Ret = (Value % 2 == 0)
    if (Ret == True):  #Reminder is 0
        print("Its is Even no")
    else:
        print("Its is Odd no")
   

if __name__ == "__main__":
    main()
