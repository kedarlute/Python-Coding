class Arithematic: # Achieve Encapcuslation
    def __init__(self,A,B): # default constructor and parametrised constructor
        self.No1 = A  # Contsructor is used to initialize the values of class variables
        self.No2 = B  # No logic is written in constructor, it is used to initialize the values of class variables

    def Addition(self): # Add self to avoid TypeError
        No1 = 5 # local ticket - local variable
        Ans = self.No1+self.No2
        #Ans = No1+self.No2
        return Ans
  
    def Substraction(self): # Add self to avoid TypeError
        Ans = self.No1-self.No2
        return Ans

print("Enter First No: ")
Value1 = int(input())
print("Enter Second No: ")
Value2 = int(input())

Aobj = Arithematic(Value1,Value2)

#Ret= Addition(Aobj) it actually calls like this
Ret = Aobj.Addition() 
print("Addition is : ", Ret)
Ret = Aobj.Substraction() 
print("Subtraction is : ", Ret)
# Ret = Aobj.Multiplication() 
# print("Multiplication is : ", Ret)
# Ret = Aobj.Division() 
# print("Division is : ", Ret)