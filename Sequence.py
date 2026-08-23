from websockets import Data


Data1 = [10,20,25,40,"mah", 22.3344]   # List -- Array
Data2 = (10,20,30,40)   # Tuple 
Data3 = {10,20,30,40}   # Set
Data4 = {"A":10,"B":20}   # dict  - Key Value Mapping
Data5 = 'Maha'   # Str
Data1[1] = 25

print(type(Data1))
print(type(Data2))
print(type(Data3))
print(type(Data4))
print(type(Data5))