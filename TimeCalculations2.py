# Factorial -  6 - 1*3*3*4*5*6  # No Segmentation Overflow
def factorial(No):
    fact = 1
    for i in range(1,No+1): # as range starts from 1 so give +1
        fact = fact * i
    return fact    

def main():
    Value=int(input("Enter number: "))
    Ret = factorial(Value)
    #print("Factorial is : ", Ret) # "2432902008176640000" for fact=20
    print(f"Factorial is {Value} is {Ret}") 

if __name__ == "__main__":
    main()
