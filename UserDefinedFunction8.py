def BigBazar():
    print("Inside BigBazar")
    

    def Amul():
        print("Inside Amul")
    Amul() # Call inside outer function

def main():
    BigBazar() # Allowed
    #BigBazar.Amul() # AttributeError: 'function' object has no attribute 'Amul'
    #Amul() # NameError: name 'Amul' is not defined
    
if __name__ == "__main__":
    main()

