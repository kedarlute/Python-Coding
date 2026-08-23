def main():
    Size = 0
    #Arr = []  # list is class and arr is object
    Arr = list()  # list is class and arr is object
    #Arr = tuple()  # tuple is class and arr is object

    #ArrayList arr = new ArrayList();  # Java code for creating an ArrayList
    #for(i=0; i<5; i++):
    print("Enter the number : ")
    no = int(input())
    Arr.append(no)
    print("Enter the number of elements : ")
    Size = int(input())
    print("Enter the elements: ")
    for i in range(Size):  # range loop for taking input from user (for 
        no=int(input())
        Arr.append(no)
        
    print(Arr)
    
if __name__ == "__main__":
    main()