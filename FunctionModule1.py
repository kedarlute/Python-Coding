import Marvellous 

def Subtraction(No1, No2):
    Ans = No1 - No2
    return Ans

def main():
    print("Enter First No: ")
    Value1 = int(input())    
    print("Enter Second No: ")
    Value2 = int(input())
    Ret = kedar.Addition(Value1, Value2) # Call Function from diff file
    print("Addition is : ", Ret)
    Ret = Subtraction(Value1, Value2)
    print("Subtraction is : ", Ret)
    

if __name__ == "__main__":
    main()