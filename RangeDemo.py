Data = range(1,5,1) # 0,1,2,3,4  range(5) = range(1,5,1)
# for (i=0;i<5;i++)
print(Data)
print(type(Data))

Data1 = range(1,7) # 0,1,2,3,4,5,6
# for (i=0;i<7;i++)
print(Data1)
Data2 = range(3,9,2)
# for (i=3;i<9;i=i+2)
print(Data2)
print(len(Data2)) # o/p =3 ; "3", "5", "7" -- "9" is not considered
print(len(Data1))
print(len(Data))