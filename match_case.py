# enter any two number and enter operator(*,-,/,+,=)
choice=input("please enter operator:")
a=int(input("please enter your 1st number:"))
b=int(input("please enter your 2nd number:"))
match choice:
    case "+":
        print(a+b)
    case "-":
        print(a-b)
    case "*":
        print(a*b)

    case "/"  :
        print(a/b)   
    case  _:
        print("this choice is not available in your code .please enter your right choice again")          