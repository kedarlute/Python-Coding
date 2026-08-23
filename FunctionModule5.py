#import Marvellous as MI  # Use Alias for short name or reference
#from Marvellous import Addition # Best then import as no need from Alias
#from Marvellous import Subtraction # Best then import as no need from Alias
#from Marvellous import Addition, Subtraction # Best then import as no need from Alias
from Marvellous import *  # * - get all functions from another file

def main():
    print("Enter First No: ")
    Value1 = int(input())    
    print("Enter Second No: ")
    Value2 = int(input())
    Ret = Addition(Value1, Value2) # No Alias needed and Call Function from diff file
    print("Addition is : ", Ret)
    Ret = Subtraction(Value1, Value2)
    print("Subtraction is : ", Ret)
    Ret = Multipliction(Value1, Value2)
    print("Multipliction is : ", Ret)
    Ret = Division(Value1, Value2)
    print("Division is : ", Ret)

if __name__ == "__main__":
    main()