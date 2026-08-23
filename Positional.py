def Area(Radius , PI):  # one to one mapping parameter
    return PI * Radius * Radius 

def main():
    Ret = Area(10.5, 3.14)
    print("Area of Circle is : ", Ret)

   
    
if __name__ == "__main__":
    main()
