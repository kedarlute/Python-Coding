# Accept : Multiple Parameter
# Return : Multiple return statement 

def Marvellous(Value1, Value2, Value3, Value4):
    print("Inside Marvellous : ", Value1)
    print("Inside Marvellous : ", Value2)
    return 21,"51","61"

def main(): 
    Ret1, Ret2, Ret3 = Marvellous(11,20,30,40)
    print("Return values are :", Ret1, Ret3)

main()
