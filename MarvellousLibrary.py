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
