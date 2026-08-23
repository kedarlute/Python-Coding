class Book:
    def __init__(self):
       self.title = "Python"
       self.author = "John"
       self.pages = 200

    def Bookread(self): # self will use in constructor to initialize the object of the class. It is a reference to the current instance of the class. It is used to access variables that belongs to the class.
        print(self.title)
        print(self.pages)
    
    def Bookread(self): # self will use in constructor to initialize the object of the class. It is a reference to the current instance of the class. It is used to access variables that belongs to the class.
        print(self.title)
        print(self.author)

obj = Book()
obj.Bookread()

