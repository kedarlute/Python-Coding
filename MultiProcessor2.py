import os
import time
import multiprocessing
#global interpretar lock - gil
# Process is usedfor complex computation, complex logic. It has identity. heavy duty working load
# Thread is used mostly for IO, FILE IO, File upload/download. Independent worker thread with no identity
# Worker thread just executes its given task
# Thread LifeCycle -- Creation->Start->Running->Wait/Sleep->Terminate
# Creation - Thread.thread 
# Start - t1.start()
# Running -- controlled by Python Virtual machine based on scheduling

def SumEven(No):  #2+4+6+8=
    print(f"PID of SumEven process is: {os.getpid()} PPID of SumEven: {os.getppid()}")
    Sum = 0
    for i in range(2,No,2): # starts from 2 for even
        Sum = Sum + i
    print("Summation of even : ", Sum) # 20

def SumOdd(No):  # 1+3+5+7+9=25
    print(f"PID of SumOdd process is: {os.getpid()} PPID of SumOdd: {os.getppid()}")
    Sum = 0
    for i in range(1,No,2): # starts with even
        Sum = Sum + i
    print("Summation of Odd : ", Sum) # 25

def main():
    print(f"PID of Main process is: {os.getpid()} PPID of Main: {os.getppid()}")
    
    start_time = time.perf_counter() 
        
    t1=multiprocessing.Process(target=SumEven, args={100,})
    t2=multiprocessing.Process(target=SumOdd, args={100,})
    t1.start()
    t2.start()
    t1.join() # Main or PArent Thread waits till thread is completed/terminated
    t2.join()
    end_time = time.perf_counter()

    print (f"Time required is {end_time-start_time:.4f} Seconds")

# PID of Main process is: 9536 PPID of Main: 24028
# PID of SumEven process is: 17716 PPID of SumEven: 9536
# Summation of even :  2450
# PID of SumOdd process is: 13140 PPID of SumOdd: 9536
# Summation of Odd :  2500
# Time required is 0.1437 Seconds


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