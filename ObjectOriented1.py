class Arithematic:
    def Addition(self,No1, No2): # Add self to avoid TypeError
        Ans = No1+No2
        return Ans

    def Substraction(self,No1, No2): # Add self to avoid TypeError
        Ans = No1-No2
        return Ans

Aobj = Arithematic()
print("Enter First No: ")
Value1 = int(input())
print("Enter Second No: ")
Value2 = int(input())

#Ret= Addition(Aobj,Value1,Value2)
Ret = Aobj.Addition(Value1,Value2) 
print("Addition is : ", Ret)
Ret = Aobj.Substraction(Value1,Value2) 
print("Subtraction is : ", Ret)