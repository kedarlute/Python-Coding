def CheckEven(No):
    if (No % 2 == 0):  #Reminder is 0
        print("Its is Even no")
    else:
        print("Its is Odd no")    


def main():
    Value = int(input("Enter number : "))
    CheckEven(Value)
    
if __name__ == "__main__":
    main()
