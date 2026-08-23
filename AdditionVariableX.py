No1 = 0  # Even if you declare and intialise variable input takes as str by default
No2 = 0

print("Enter First Number : ")
No1= int(input()) # "10" - Typecast at start

print("Enter Second Number : ")
No2= int(input())  # "11" Typecast at start from string to int as input takes by default str

# Ans = (int)No1 + (int)No2 # Type Cast to int will give error as syntax is wrong
#Ans = int(No1) + int(No2) # Type Cast to int
Ans = (int)(No1) + (int)(No2) 
print("Addition is : ", Ans)  