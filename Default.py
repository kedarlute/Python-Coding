def Area(Radius , PI=3.14):  # default value for PI, if not provided, it will take 3.14
    Ans = PI * Radius * Radius 
    return Ans

def main():
    Ret1 = Area(10.5) 
    print("Area of Circle is : ", Ret1)

    Ret2 = Area(10.5,7.12) # override default value of PI
    print("Area of Circle is : ", Ret2)
  
if __name__ == "__main__":
    main()
