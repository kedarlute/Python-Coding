def main():
    Data = (10,20,30,40) # Bracket is ( )
    print(type(Data)) # <class 'list'>
    print(len(Data))  # 4

    print(Data[0])
    print(Data[1])
    print(Data[2])
    print(Data[3])

    # Immutable data, cannot change
    Data[1]=21 # Immutable data TypeError: 'tuple' object does not support item assignment
    print(Data[1])    

if __name__ == "__main__":
    main()
