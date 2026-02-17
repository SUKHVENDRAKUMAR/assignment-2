ch=input("please enter your alphabet:")
ch=ord(ch)
if ch>=65 and ch<=90:
    ch=ch+32
else:
    ch=ch-32
print(chr(ch)) 

