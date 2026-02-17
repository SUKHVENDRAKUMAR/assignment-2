#prime number or not prime number
# n=int(input("please enter any number:"))
# count=0
# for i in range(1,n+1):
#     if n%i==0:
#         count=count+1

# if count==2:
#     print("this is a prime number") 
# else:
#     print("this is not prime number")      

#fibbonacci series --------?
# n=int(input("please enter any number:"))
# a,b=0,1
# i=2
# print(a,b,end=" ")
# for i in range(2,n+1):
#     c=a+b
#     print(c,end="  ")
#     a=b
#     b=c


#please enter any 10 number run time and print the sum and avg.......?
# l=[]
# l.append(int(input("please enter 1st number:")))
# l.append(int(input("please enter 2nd number:")))
# l.append(int(input("please enter 3rd number:")))
# l.append(int(input("please enter 4rth number:")))
# l.append(int(input("please enter 5th number:")))
# l.append(int(input("please enter 6th number:")))
# l.append(int(input("please enter 7th number:")))
# l.append(int(input("please enter 8rth number:")))
# l.append(int(input("please enter 9th number:")))
# l.append(int(input("please enter 10th number:")))
# sum=0
# for i in l:
#     sum=sum+i 

# avg=sum%10
# print(f"sum={sum} and Average={avg}")


# enter any 10 number run time and print the even number sum and display the total number is even
# l=[]
# l.append(int(input("please enter 1st number:")))
# l.append(int(input("please enter 2nd number:")))
# l.append(int(input("please enter 3rd number:")))
# l.append(int(input("please enter 4rth number:")))
# l.append(int(input("please enter 5th number:")))
# l.append(int(input("please enter 6th number:")))
# l.append(int(input("please enter 7th number:")))
# l.append(int(input("please enter 8rth number:")))
# l.append(int(input("please enter 9th number:")))
# l.append(int(input("please enter 10th number:")))
# evensum=0
# for i in l:
#     if i%2==0:
#         evensum=evensum+i

# print(evensum)  



#enter any number and print the foctorial .....?
# n=int(input("please enter any number:"))
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
#     print(n,end=" ")
#     n=n-1
#     if i==0:
#         exit()
#     else:
#         print("*",end=" ")

# print("=",fact)   



# #enter any number and print the even number .....?
# import time
# n=int(input("please enter any number:"))
# for i in range(0,n+1,2):
#     print(i,end="  ",flush=True)
#     time.sleep(1)


# #enter any number and print the odd number .....?
# import time
# def odd(n):
#     for i in range(1,n+1,2):
#         print(i,end="  ",flush=True)
#         time.sleep(1)

# odd(n=int(input("please enter any number:")))



#print the table if you enter any number run time .....?
# n=int(input("please enter any number:"))
# for i in range(1,11):
#     print(f" {n}*{i}={n*i}")
