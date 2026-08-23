def main():
    Marks = []  # Blank List,  Ordered, Indexed, Mutable, hetrogenous
    print("Enter 5 Marks : ")
    no = int(input())
    Marks.append(no)
    no = int(input())
    Marks.append(no)
    no = int(input())
    Marks.append(no)
    no = int(input())
    Marks.append(no)
    no = int(input())
    Marks.append(no)
    
    print("Marks : ", Marks)  # Marks :  [11, 21, 51, 101]

if __name__ == "__main__":
    main()