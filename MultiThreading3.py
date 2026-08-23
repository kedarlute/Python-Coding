import threading #Thread module emulating a subset of Java's threading model.

def Display(No): # pass parameter
    #TypeError: __main__.Display() argument after * must be an iterable, not int
    print(f"Inside Display {No}", threading.get_ident()) 
    
    
    # diff thread as we have now created new thread and started it
    #Inside Display 24292    

def main():
    print("Inside Main", threading.get_ident())
    #Inside Main 10988
    #Thread module emulating a subset of Java's threading model.
    tobj = threading.Thread(target=Display, args=(11,) ) # do not use () as internally it will call 
    # Error when no args # TypeError: Display() missing 1 required positional argument: 'No'
    #    # Empty tuple
    # t1 = ()

    # # Single-element tuple (note the comma!)
    # t2 = (11,)

    # # Multiple elements
    # t3 = (1, "hello", True)
    tobj.start() # same as Thread.start() in java
    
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