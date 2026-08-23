class Library():
    def __init__(self):
       self.title = "Python"
       self.author = "John"
       self.price = 88
       self.__xyz = "Private" # private variable, it can be accessed only within the class. It cannot be accessed outside the class. It is a convention to use double underscore before the variable name to make it private.
    
    def Bookread(self): # self will use in constructor to initialize the object of the class. It is a reference to the current instance of the class. It is used to access variables that belongs to the class.
        print(self.title)
        print(self.author)

class BookStore():
    def __init__(self):
       self.title = "Python"
       self.author = "John"
       self.name = "BookStore"
       self.price = 99
    def Bookread(self): # self will use in constructor to initialize the object of the class. It is a reference to the current instance of the class. It is used to access variables that belongs to the class.
        print(self.title)
        print(self.author) 
        #print(self.__xyz)

class Book(Library, BookStore): # Inheritance is achieved here, Book class is inheriting the properties of Library class. This is called inheritance in python.
    def __init__(self):
       self.title = "Python"
       self.pages = 200
       
       BookStore.__init__(self)
       Library.__init__(self)

    def Bookread(self): # self will use in constructor to initialize the object of the class. It is a reference to the current instance of the class. It is used to access variables that belongs to the class.
        print(self.title)
        
        print(self.pages)
        print(self.price) # from Library class java Library = new Library(); Library.price
        print(self.name) # from Bookstore class
        print(self._Library__xyz) 
       
for obj in [Book(), BookStore(), Library()]:  # List of objects of different classes. This is called polymorphism in python.
    obj.Bookread() # function overriding is achieved here, same function name but different implementation in different classes. This is called polymorphism in python.

