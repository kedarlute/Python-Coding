import time
import multiprocessing
import os

def SumCube(No):
    print("Process is running with PID: ",os.getpid())

    Sum = 0
    for i in range(1,No+1):
        #Sum = Sum + (i * i * i)
        Sum = Sum + (i ** 3) #Power
    return Sum

def main():
    Data = [10000000,20000000, 30000000, 40000000, 50000000]
    Result = []
    
    start_time = time.perf_counter()
    # Multi core "map" - when operation are same; in this list we doing only cube operations for all list elements
    # Multi core - heavy processing/heavy cpu load.
    # Multi core is more faster then Multi processor
    pobj = multiprocessing.Pool()  # Pool Object
    #multiprocessing.pool()  # Pool Object
    # multi process, multi core, multi threading programming
    # map available inside Pool class
    # https://docs.python.org/3/library/multiprocessing.html

    # Core 1->use Data[0]; Core 2 -> Data[1], Core 3 -> Data[2] 
    # map because only one function call and similar/one operation but in list
    Result = pobj.map(SumCube, Data)  # Filter-map-reduce -- 
    pobj.close()
    pobj.join()  # wait till all thread are complete
    end_time = time.perf_counter()
   
    print("Result is : ")
    print(Result)
    print(f"Time Required is:  {end_time-start_time:.4f} Seconds")

# Process is running with PID:  11124
# Process is running with PID:  23536
# Process is running with PID:  4648
# Process is running with PID:  5892
# Process is running with PID:  22784
# Result is : 
# [2500000500000025000000000000, 40000004000000100000000000000, 202500013500000225000000000000, 640000032000000400000000000000, 1562500062500000625000000000000]
# Time Required is:  8.4722 Seconds   

if __name__ == "__main__":
    main()

# (variable) def Pool(
#     processes: int | None = None,
#     initializer: ((...) -> object) | None = None,
#     initargs: Iterable[Any] = (),
#     maxtasksperchild: int | None = None
# ) -> Pool