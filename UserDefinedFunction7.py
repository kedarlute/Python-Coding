# def Calculation(No1, No2): # Combine add, subtract, multiply and divide in one function
#     Mult = No1 * No2
#     Div = No1 / No2
#     return Mult, Div

def Calculation(No1, No2): # Combine add, subtract, multiply and divide in one function
    return No1 * No2, No1 / No2

def main():
    Value1 = int(input("Enter First No : ")) # Get input from user for first number
    Value2 = int(input("Enter Second No : ")) # Get input from user for second number
    Ret1, Ret2 =Calculation(Value1, Value2)

    print ("Multiplication is : ", Ret1)    
    print ("Division is : ", Ret2)    
   
if __name__ == "__main__":
    main()
