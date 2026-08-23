def CheckEven(No):
    # return (No % 2 == 0)
    if (No % 2 == 0):  #Reminder is 0 
        return True
    else:
        return False   


def main():
    Value = int(input("Enter number : "))
    Ret = CheckEven(Value)
    if (Ret == True):  #Reminder is 0
        print("Its is Even no")
    else:
        print("Its is Odd no")
    

if __name__ == "__main__":
    main()
