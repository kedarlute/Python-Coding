import time
def SumCube(No):
    Sum = 0
    for i in range(1,No+1):
        #Sum = Sum + (i * i * i)
        Sum = Sum + (i ** 3) #Power
    return Sum

def main():
    Data = [10000000,20000000, 30000000, 40000000, 50000000]
    Result = []
    
    start_time = time.perf_counter()
    for value in Data:
        Ret = SumCube(value) #take one by one from Data
        Result.append(Ret)  # Add in list for result

    end_time = time.perf_counter()
   
    print("Result is : ", Result)
    print(f"Time Required is:  {end_time-start_time:.4f} Seconds")
    
#     Result is :  [2500500025000000, 40004000100000000, 202513500225000000, 640032000400000000, 1562562500625000000]
# Time Required is:  0.0122

# Result is :  [250000500000250000000000, 4000004000001000000000000, 20250013500002250000000000, 64000032000004000000000000, 156250062500006250000000000]
# Time Required is:  1.5726 Seconds

# Result is :  [2500000500000025000000000000, 40000004000000100000000000000, 202500013500000225000000000000, 640000032000000400000000000000, 1562500062500000625000000000000]
# Time Required is:  15.1954 Seconds
if __name__ == "__main__":
    main()