print("** Variable Number of Arguments ***")
#print("*{50}-")
def Display(*Data):  # Not a pointer; variable number of arguments
    print(Data)  # (10,20)
    print(type(Data))

def main():
    Display(10,20) # Tuple
    Display(10,20,30,40,50,60,70) # Tuple
    Display(10,45.9,True,"Pune") # Tuple
    
    
if __name__ == "__main__":
    main()
