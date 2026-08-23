import time 
# Factorial -  6 - 1*3*3*4*5*6  # No Segmentation Overflow
def factorial(No):
    fact = 1
    
    for i in range(1,No+1): # as range starts from 1 so give +1
        fact = fact * i
    return fact    

def main():
    Value=int(input("Enter number: "))
    start_time= time.perf_counter()  # exact seconds better then time.time()
    Ret = factorial(Value)
    end_time = time.perf_counter() # Performance counter for benchmarking.    
    #print("Factorial is : ", Ret) # "2432902008176640000" for fact=20
    print(f"Factorial is {Value} is {Ret}") 
    #Factorial is 20 is 2432902008176640000
    print(f"Time Required is : {end_time-start_time:.5f} seconds")   # 5 decimal  
    #Time Required is : 0.00001 seconds
    # CPU speed - GHz - 12th Gen Intel(R) Core(TM) i5-1235U (1.30 GHz)
if __name__ == "__main__":
    main()
