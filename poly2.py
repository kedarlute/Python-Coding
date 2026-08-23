class Test:
    def add(self, a):
        print(a)

    def add(self, a, b=0):
        print(a + b)

obj1 = Test()
obj1.add(10, 20) # This will call the second add method and print 30
obj1.add(10) # This will call the first add method and print 10