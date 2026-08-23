class Arithematic: # Achieve Encapcuslation
    def __init__(self,A,B): # default constructor and parametrised constructor
        self.No1 = A
        self.No2 = B

    def Addition(self): # Add self to avoid TypeError
        Ans = self.No1+self.No2
        return Ans

    def Substraction(self): # Add self to avoid TypeError
        Ans = self.No1-self.No2
        return Ans

Aobj = Arithematic() # TypeError: Arithematic.__init__() missing 2 required positional arguments: 'A' and 'B'
print("Enter First No: ")
Value1 = int(input())
print("Enter Second No: ")
Value2 = int(input())

#Ret= Addition(Aobj,Value1,Value2) it actually calls like this
Ret = Aobj.Addition(Value1,Value2) 
print("Addition is : ", Ret)
Ret = Aobj.Substraction(Value1,Value2) 
print("Subtraction is : ", Ret)