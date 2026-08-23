def main():
    #Marks = tuple()
    #Marks = []  # list/tuple/set is class and Marks is a object
    Marks = list()  # list/tuple/set is class and Marks is a object 
    print("Enter 3 Marks : ")
    
    no = int(input())
    Marks.append(no)
    no = int(input())
    Marks.append(no)
    no = int(input())
    Marks.append(no)
    
    print("Marks : ", Marks)  # Marks :  [11, 23, 2]

if __name__ == "__main__":
    main()