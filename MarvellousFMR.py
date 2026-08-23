from functools import reduce  # filter and map does not need import

CheckEven = lambda No: No % 2 == 0
Increment = lambda No : No + 1
Addition = lambda No1, No2: No1 + No2

def filterX(Task, Elements):
    Result = []
    for no in Elements:
        ret = Task(no)  #call CheckEven(no)
        if ret == True:
           Result.append(no) # Add Even no one by one in Result list
    return Result       

def mapX(Task, Elements):
    Result = []
    for no in Elements:
        ret = Task(no)
        Result.append(ret) # Add Increment no one by one in Result list
    return Result   

def reduceX(Task, Elements):
    Sum = 0
    for no in Elements:
        Sum = Task(Sum,no) # call Addition
    return Sum    


def main():
    Data = [13,12,8,10,11,20]
    print("Input Data is : ", Data) # Input Data is :  [13, 12, 8, 10, 11, 20]
  
    FData = list(filterX(CheckEven, Data))  #Typecast to list
    print("Data after filterX : ", FData) # Data after filter :  [12, 8, 10, 20]

    Mdata = list(mapX(Increment, FData))
    # Map accepts values and not true or False
    print("Data after MapX : ", Mdata) # Data after Map :  [13, 9, 11, 21]

    Rdata = reduceX(Addition, Mdata)  # does not give list but integer value after addition
    print("Data after ReduceX : ", Rdata) # Data after Reduce :  54
 
if __name__ == "__main__":
    main()    