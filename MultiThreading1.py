import threading #Thread module emulating a subset of Java's threading model.
#getpid is there but not gettid

def Display():
    print("Inside Display", threading.get_ident()) 
    # same thread as we have not created any thread
    #Inside Display 23788

def main():
    print("Inside Main", threading.get_ident())
             #Inside Main 23788
    # NameError: name 'threading' is not defined. Did you forget to import 'threading'?
    
    Display()
   
    
if __name__ == "__main__":
    main()