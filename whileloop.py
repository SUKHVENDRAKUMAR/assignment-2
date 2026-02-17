# enter any number and print the factorial ...........using while loop
# n=int(input("please enter your any number:"))
# i=1
# fact=1
# while i<=n:
#     fact=fact*i
#     i=i+1
# print(fact)    

#enter any number and print the number is prime and not prime .....using while loop

# n=int(input("please enter any number :"))
# i=1
# count=0
# while i<=n:
#     if n%i==0:
#         count=count+1
#     i=i+1

# if count==2:
#     print("prime number ")  
# else:
#     print("not prime")    


# enter any 10 number and print the average .....using while loop
# l=[]
# print("please enter 10 number,do you want")
# l.append(float(input("please enter 1st  number:")))
# l.append(float(input("please enter 2nd number:")))
# l.append(float(input("please enter 3rd number:")))
# l.append(float(input("please enter 4rth  number:")))
# l.append(float(input("please enter 5th number:")))
# l.append(float(input("please enter 6th number:")))
# l.append(float(input("please enter 7th number:")))
# l.append(float(input("please enter 8rth number:")))
# l.append(float(input("please enter 9th number:")))
# l.append(float(input("please enter 10th number:")))

# i=0
# sum=0
# while i<(len(l)):
    
#     sum=sum+l[i]
#     i=i+1 

# avg=sum/len(l)    
# print(f"average={avg}") 
      
# 2nd method......?
# i=1
# sum=0

# print("please enter any 10 number")
# while i<=10:
#     num=int(input(f"please enter {i} number:"))
#     sum=sum+num
#     i=i+1


# avg=sum/10   

# print(f"average={avg}")



# 8. Enter any 10 nos. at run time & display all even nos. & total 
# # of all even nos.? using while loop?
# i=1
# eventotal=0

# print("please enter your any 10 even number .do you want")
# while i<=10:
#     num=float(input(f"enter {i} number:"))
#     i=i+1 
#     if num%2==0:
#         eventotal=eventotal+num
# print("total number is even")
# print(f"eventotal={eventotal}")        
# 9. Enter any 10 nos. at run time & display all odd nos. & total 
# of all even nos.? using while loop?

# i=1
# oddtotal=0
# print("please enter your any 10  odd number .do you want")
# while i<=10:
#     num=float(input(f"enter {i} number:"))
#     i=i+1 
#     if num%2!=0:
#         oddtotal=oddtotal+num
# print("total number is odd")
# print(f"totalodd={oddtotal}")        



# question- enter any 10 number at run time & total even and total odd....using while loop...........?
# i=1
# eventotal=0
# oddtotal=0
# print("please enter your any 10 even number and odd number .do you want")
# while i<=10:
#     num=float(input(f"enter {i} number:"))
#     i=i+1 
#     if num%2==0:
#         eventotal=eventotal+num
#         print(" number is even") 
#     else:
#         oddtotal=oddtotal+num
#         print(" number is odd")

# print(f"eventotal={eventotal} and oddtotal={oddtotal}") 

# run time enter any number and print table...using while loop
# n=int(input("please enter any number:"))
# i=1
# while i<=10:
# #     print(f"{n}*{i}={n*i}")
# #     i=i+1

# # n=int(input("please enter any number"))
# # for i in range(1,n+1):
# #     if i == 5:
# #         break
# #     print(i)
# print("exit() statement")
# i=1
# while i<10:
#     if i==3:
#         exit()
#     else:
#         print(i)  
#     i=i+1            
# print("continue statement")
# i=0
# while i<=10:
#     i=i+1
#     if i==3:
#         continue
#     else:
#         print(i)

# # without using conditional statement .print the 1 to 100 even number using while loop......?
# import time
# n=int(input("please enter your number:"))
# i=2
# while i<=n:
#     print(i,end=" ",flush=True)
#     time.sleep(1)
#     i+=2

# without using conditional statement .print the 1 to 100 odd number using while loop......?
# import time
# n=int(input("please enter your number:"))
# i=1
# while i<=n:
#     print(i,end=" ",flush=True)
#     time.sleep(1)
#     i+=2


# n=int(input("please enter any number :"))
# i=2
# a,b=0,1
# print(a,b ,end=" ")
# while i<=n:
#     c=a+b
#     print(c,end=" ",)
#     a=b
#     b=c
#     i=i+1
# n=int(input("Please enter any number:"))
# i=1
# while n>0:
#     i=i*n
#     print(n,end=" ")
#     n=n-1
#     if n==0:
#         break
#     else:
#         print("*",end=" ")  

# print("=",i) 
# i=1
# sum=0
# l=[]
# while i<=10:
#     num=int(input(f"please enter {i} number :"))
#     if num%2==0:
#         l.append(num)
#         sum=sum+num
#     i=i+1


# print(f"all even={l},sum={sum}") 
# import time   
# n=int(input("Please enter any number:"))
# i=0
# while i<n:
#     i=i+1
#     if i==4:
#         continue
#     else:
#         print(i)
#         time.sleep(1)


# print("welcome to ducat")      
# n=int(input("please enter any number:"))
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
#     print(n,end=" ")
#     n=n-1
#     if i==0:
#         break
#     else:
#         print("*",end=" ")

# print("=",fact)    

# n=int(input("please enter any number:"))
# sum=0
# for i in range(1,n):
#     if n%i==0:
#      sum=sum+i
#     else:
#        sum=sum+i
# if sum==n:
#    print("this is a perfect number")

# n=int(input("please enter any number:"))
# copy=n
# rev=0

# # while n>0:
# #     rev=rev*10+n%10
# #     n=n//10

# # if copy==rev:
# #     print("this is a pallindromic number") 
# # else:
#     print("this is not pallindromic number")


# str=input("please enter any string:")

# b=""
# for i in range(len(str)-1,-1,-1):
#     b=b+str[i]


# if b==str:
#     print("this is  a pallindromic")
# else:
#     print("this is not pallindromic")













    









   



      
   



