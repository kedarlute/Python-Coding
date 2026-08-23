Addition = lambda No1, No2 :No1+No2

Substraction = lambda No1, No2 : No1-No2    

print("Enter First No: ")
Value1 = int(input())
print("Enter Second No: ")
Value2 = int(input())

Ret = Addition(Value1,Value2)
print("Addition is : ", Ret)
Ret = Substraction(Value1,Value2)
print("Subtraction is : ", Ret)