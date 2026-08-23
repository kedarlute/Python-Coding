import Marvellous as MI  # Use Alias for short name or reference

def Subtraction(No1, No2):
    Ans = No1 - No2
    return Ans

def Multipliction(No1, No2):
    Ans = No1 * No2
    return Ans

def Division(No1, No2):
    Ans = int(No1 / No2)
    return Ans

def main():
    print("Enter First No: ")
    Value1 = int(input())    
    print("Enter Second No: ")
    Value2 = int(input())
    Ret = MI.Addition(Value1, Value2) # Call Function from diff file
    print("Addition is : ", Ret)
    Ret = Subtraction(Value1, Value2)
    print("Subtraction is : ", Ret)
    Ret = Multipliction(Value1, Value2)
    print("Multipliction is : ", Ret)
    Ret = Division(Value1, Value2)
    print("Division is : ", Ret)

if __name__ == "__main__":
    main()