#Question..1
# def even():
#     for i in range(0,101,2):
#         print(i,end=" ")
# even() 


#Question...2
# def odd():
#     for i in range(1,101,2):
#         print(i,end=" ")
# odd()    


#question...3
# def table(n):
#     for i in range(1,11):
#         print(f"{n}*{i}={n*i}")

# table(n=int(input("please enter any number:")))        



# # #Question....4
# def fact(n):
#     i=1
#     while n>0:
#         i=i*n
#         print(n,end=" ")
#         n=n-1
#         if n==0:
#             break
#         else:
#             print("*",end=" ")
#     return(i)
# print("=",fact(n=int(input("please enter any number:"))))


#Question....5
# def prime(n):
#     i=1
#     count=0
#     while i<=n:
#         if n%i==0:
#             count=count+1
#         i=i+1

#     if count==2:
#         print("prime number") 
#     else:
#         print("not prime number")   

# prime(n=int(input("please enter any number:")))        


#Question......6
# def fibbo(n):
#     i=2
#     a,b=0,1
#     print(a,b,end=" ")
#     while i<n:
#         c=a+b
#         print(c,end=" ")
#         a=b
#         b=c
#         i=i+1

# fibbo(n=int(input("please enter any number:")))        


#Question......7
# def even_odd():
#     n=int(input("please enter any number:"))
#     if n%2==0:
#         return "Even=",n
#     else:
#         return "Odd=",n  
    
# print(even_odd())   



#Question.......8
# def cube(n):  
#     cube=n**3
#     return cube

# result=cube(n=int(input("please enter any number:")))
# print(result)


#Question........9
# def square(n):
#     s=n**2
#     return s

# result=square(n=int(input("please enter any number:")))
# print(result)
