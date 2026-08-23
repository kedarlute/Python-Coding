def Area(Radius , PI):
    Ans = PI * Radius * Radius 
    return Ans

def main():
    Ret = Area(PI=3.14,Radius=10.5) # Give names to parameter, sequence does not matter
    #TypeError: Area() got an unexpected keyword argument 'Rads'. Did you mean 'Radius'?
    #Ret = Area(PI=3.14,10.5) # Does not work, need keyword name for all
    # SyntaxError: positional argument follows keyword argument
    print(f"Area of Circle is : {Ret}")
    print(f"Area of Circle2 is : {Ret}")
    print(f"Area of Circle3 is : {Ret}")
    print("Area of Circle5 is : ", Ret)
    print("Area of Circle6 is : ")
    print("Area of Circle7 is : ")
  
if __name__ == "__main__":
    main()
