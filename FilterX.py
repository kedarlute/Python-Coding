#def CheckEven(No):
#    return (No % 2 == 0)

def main():
    Data = [11,8,10,20, "test"]
    print("Input Data is : ", Data)
  
   # FData = tuple(filter(lambda No : (No % 2 == 0), Data))  #Typecast to tuple -condition or expression should return True or False
    FData = tuple(map(lambda No : (No.upper()), Data))  #Typecast to tuple - logic or increment/decrement should return value and not True or False
    
    print("Data after filter : ", FData) 
    
    
if __name__ == "__main__":
    main()    

#FData = filter(Data, CheckEven) #TypeError: 'function' object is not iterable
    # Pass Function CheckEven as parameter
    # filter(Iterable, Function)
    # Return an iterator yielding those items of iterable for which function(item) is true. If function is None, return the items that are true.
    # Should return True or False
    # Filter, map, reduce are higher order functions on lists. They take function as parameter and return an iterator.
