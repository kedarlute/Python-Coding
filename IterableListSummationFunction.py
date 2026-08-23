def Summation(Data):
    Sum=0
    for no in Data:
        Sum = Sum + no
    return Sum  

def main():
    Marks = [78,90,56,98,77]  # Ordered, Indexed, Mutable, hetrogenous
    Ret = Summation(Marks)
    print("Sum is : ", Ret)

if __name__ == "__main__":
    main()