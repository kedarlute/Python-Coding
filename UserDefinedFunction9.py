def BigBazar():
    print("Inside BigBazar")

    #Amul() #UnboundLocalError: cannot access local variable 'Amul' where it is not associated with a value

    def Amul():
        print("Inside Amul Icream parlor")

    Amul() # Call inside outer function

def main():
    BigBazar() # Allowed
    
    
if __name__ == "__main__":
    main()
