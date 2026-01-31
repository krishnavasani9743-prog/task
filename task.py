p=int(input("enter principal:"))
r=int(input("enter rate:"))
t=int(input("enter time:"))
si=(p * r * t)/100
print("simple interest=", si)


#find maximum of 2 numbers
a=int(input("enter first numbers:"))
b=int(input("enter second numbers:"))
if a > b:
print("maximum=",a)
else:
print("maximum=",b)  

# print numbers 1 to 5 
for i in range(1,6):
print(i) 


#find length of a string
s=input("enter a string:")
print("length=",len(s)) 


#print a welcome  message
print("welcom to python programming!")