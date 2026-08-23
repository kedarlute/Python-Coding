import time
import threading
#global interpretar lock - gil
# Use thread 

def SumEven(No):  #2+4+6+8=20
    Sum = 0
    for i in range(2,No,2): # starts from 2 for even
        Sum = Sum + i
    print("Summation of even : ", Sum) # 20

def SumOdd(No):  # 1+3+5+7+9=25
    Sum = 0
    for i in range(1,No,2): # starts with even
        Sum = Sum + i
    print("Summation of Odd : ", Sum) # 25

def main():
    start_time = time.perf_counter() 
        
    t1=threading.Thread(target=SumEven, args={10000000,})
    t2=threading.Thread(target=SumOdd, args={10000000,})
    t1.start()
    t2.start()
    end_time = time.perf_counter()

    print (f"Time required is {end_time-start_time:.4f} Seconds")
    # Time required is WRONGLY displayed before sumation of odd and even thread is executed.
    # we need to use JOIN
#   Time required is 0.0668 Seconds 
#   Summation of even :  24999995000000
#   Summation of Odd :  25000000000000
    
if __name__ == "__main__":
    main()

# class Thread(
#     group: None = None,
#     target: ((...) -> object) | None = None,
#     name: str | None = None,
#     args: Iterable[Any] = (),
#     kwargs: Mapping[str, Any] | None = None,
#     *,
#     daemon: bool | None = None
# )

# This constructor should always be called with keyword arguments. Arguments are:

# group should be None; reserved for future extension when a ThreadGroup
# class is implemented.

# target is the callable object to be invoked by the run()
# method. Defaults to None, meaning nothing is called.

# name is the thread name. By default, a unique name is constructed of
# the form "Thread-N" where N is a small decimal number.