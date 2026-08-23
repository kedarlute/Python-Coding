def SumEven(No):  #2+4+6+8=20
    Sum = 0
    for i in range(2,5,1): # starts from 2 for even range (start, stop, step) range (1,10,1) for(i=1; i<10; i+2)
        Sum = Sum + i
    print("Summation of even : ", Sum) # 20

def SumOdd(No):  # 1+3+5+7+9=25
    Sum = 0
    for i in range(1,No,2): # starts with even
        Sum = Sum + i
    print("Summation of Odd : ", Sum) # 25

def main():
    SumEven(10)
    SumOdd(10)
    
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