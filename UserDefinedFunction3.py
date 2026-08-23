# Accept : One Parameter
# Return : One value return statement 

def Marvellous(Value):
    print("Inside Marvellous : ", Value)
    return 21

def main():
    Ret =Marvellous(11) # NameError: name 'Ret' is not defined. Did you mean: 'set'?
    #print("Return Main1 is :", Ret) 



if __name__ == "__main__":
    main()
