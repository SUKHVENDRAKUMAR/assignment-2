ch=input("please enter your character:")
ch=ord(ch)
if ch>=65 and ch<=90:
    print("Your character is capital ")
if ch>=97 and ch<=122:
    print("Your character is small ")  
if ch>=48 and ch<=57:
    print("Your character is number ")   
if ch>=0 and ch<=47 or ch>=58 and ch<=64 or ch>=91 and ch<=96 or ch>=123 and ch<=127:
    print("your character is special symbol")        