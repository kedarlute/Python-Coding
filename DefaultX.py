# Always give default value at end, you can give multiple default value for multiple parameter
def Area(PI=3.14, Radius): # SyntaxError: parameter without a default follows parameter with a default
    Ans = PI * Radius * Radius 
    return Ans

def main():
    Ret1 = Area(10.5) 
    print("Area of Circle is : ", Ret1)

    Ret2 = Area(10.5,7.12) 
    print("Area of Circle is : ", Ret2)
  
if __name__ == "__main__":
    main()
