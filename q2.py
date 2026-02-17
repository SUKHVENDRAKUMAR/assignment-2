a=int(input("please enter your first side:"))
b=int(input("please enter your second side:"))
c=int(input("please enter your third side:"))
if (a==b and b==c and c==a):
    print("your triangle is an equilateral")
if(a!=b and b!=c and a!=c):
    print("your triangle is scalene") 
if a==b and c!=a or b==c and a!=b or c==a and b!=c:
    print("isoselese")    


