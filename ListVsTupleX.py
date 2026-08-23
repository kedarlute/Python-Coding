#---------------------------------------------------------
#               List                Tuple
# Ordered       Yes                  Yes   
# Indexed       Yes                  Yes   
# Mutable       Yes                  No 
# Hetrogenous   Yes                  Yes   
#---------------------------------------------------------

def main():
    Data1 = [10,3.14,True,"Pune"] # List -- hetrogenous
    Data2 = (10,3.14,True,"Pune") # Tuple --hetrogenous but cannot update value so immutable

    print(Data1)
    print(Data2)

    print(Data1[0])
    print(Data2[0])
    

if __name__ == "__main__":
    main()
