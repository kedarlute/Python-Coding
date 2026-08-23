from functools import reduce  # filter and map does not need import

CheckEven = lambda No: No % 2 == 0
Increment = lambda No : No + 1
Addition = lambda No1, No2: No1 + No2

def main():
    Data = [13,12,8,10,11,20]
    print("Input Data is : ", Data) # Input Data is :  [13, 12, 8, 10, 11, 20]
  
    FData = list(filter(CheckEven, Data))  #Typecast to list
    print("Data after filter : ", FData) # Data after filter :  [12, 8, 10, 20]

    Mdata = list(map(Increment, FData))
    # Map accepts values and not true or False
    print("Data after Map : ", Mdata) # Data after Map :  [13, 9, 11, 21]

    Rdata = reduce(Addition, Mdata)  # does not give list but integer value after addition
    print("Data after Reduce : ", Rdata) # Data after Reduce :  54
 
if __name__ == "__main__":
    main()    