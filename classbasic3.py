class Book:
    def __init__(self):
       self.title = "Python"
       self.pages = 200

    def Bookread(self): # self will use in constructor to initialize the object of the class. It is a reference to the current instance of the class. It is used to access variables that belongs to the class.
        print(self.title)
        print(self.pages)

class Library:
    def __init__(self):
       self.title = "Python"
       self.author = "John"
       

    def Bookread(self): # self will use in constructor to initialize the object of the class. It is a reference to the current instance of the class. It is used to access variables that belongs to the class.
        print(self.title)
        print(self.author)

# obj = Book()
# obj.Bookread()

# obj1= Library()
# obj1.Bookread()

for obj in [Book(), Library()]:  # List of objects of different classes. This is called polymorphism in python.
    obj.Bookread() # function overriding is achieved here, same function name but different implementation in different classes. This is called polymorphism in python.
    