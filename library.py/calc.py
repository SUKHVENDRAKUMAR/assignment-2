def table(n):
    for i in range(1,11):
        print(f"{n}*{i}={n*i}")



def fact(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i

    return(fact)   

def even_odd():
    n=int(input("please enter any number: "))
    if n%2==0:
        print(n,"is even no")
    else:
        print(n,"is odd no")


def square(n):
    return n*n

def cube(n):
    return n**3

def fibbo(n):
    a,b=0,1
    print(a,b,end=" ")
    for i in range(2,n):
        c=a+b
        print(c,end=" ")
        a=b
        b=c

def even():
    for  i in range(2,101,2):
        print(i,end="   ")       


def odd():
    for i in range(1,101,2):
        print(i,end=" ")
    print() 


def show(): 
    i=1
    count=0
    while (i<=10):
        n=int(input("enter any no:"))
        count=count+n
        i=i+1
    avg=count/10
    print(avg) 


def check ():
    esum=0
    osum=0
    even=[]
    odd=[]
    for i in range(1,11):
        n=int(input("please enter any no:")) 
        if(n%2==0):
            even.append(n)
            esum=esum+n
        else:
            odd.append(n)
            osum=osum+n

    print("eb=ven=",even)  
    print("esum=",esum) 
    print("odd=",odd)
    print("osum=",osum)     


                  

         

