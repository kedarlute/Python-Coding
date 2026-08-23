#---------------------------------------------------------
#               List                Tuple
# Ordered       Yes                  Yes   
# Indexed       Yes                  Yes   
# Mutable       Yes                  No   
#---------------------------------------------------------

def main():
    Data1 = [50,10,30,40] # List -- Can update value
    Data2 = (10,20,30,40) # Tuple -- cannot update value so immutable
    Data3 = {"Name":"Pankaj","Age":30} # Dictionary -- Key value pair
    Data4 = {10,20,30,40} # Set -- Unordered collection of unique elements

    Data5 = [] # dynmic list    

 

    print(Data1)
    print(Data2)

    print(Data1[0])
    print(Data2[0])
    

if __name__ == "__main__":
    main()
