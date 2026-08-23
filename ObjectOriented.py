class Arithematic:
    def Addition(No1, No2):
        Ans = No1+No2
        return Ans

    def Substraction(No1, No2):
        Ans = No1-No2
        return Ans

Aobj = Arithematic()
print("Enter First No: ")
Value1 = int(input())
print("Enter Second No: ")
Value2 = int(input())

Ret = Aobj.Addition(Value1,Value2)
print("Addition is : ", Ret) # TypeError: Arithematic.Addition() takes 2 positional arguments but 3 were given
Ret = Aobj.Substraction(Value1,Value2)
print("Subtraction is : ", Ret)