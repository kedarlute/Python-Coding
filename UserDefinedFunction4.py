# Accept : Multiple Parameter
# Return : One value return statement 

def Marvellous(Value1,Value2): #TypeError: Marvellous() takes 1 positional argument but 2 were given
    print("Inside Marvellous : ", Value1)
    return Value1

def main():
    Ret = Marvellous(11,20)
    print("Return value is :", Ret) 

if __name__ == "__main__":
    main()
