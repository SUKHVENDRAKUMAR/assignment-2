bs=int(input("please enter your basic sallery:"))
if bs>35000:
    da=0.1*bs
    hra=0.2*bs
    ta=0.05*bs
else:
    da=0.05*bs
    hra=0.1*bs
    ta=0.2*bs

ns=bs+da+hra+ta

print("BASIC SALLERY=",bs,"\nDA=",da,"\nHRA=",hra,"\nTA=",ta,"\nNETSALLERY=",ns)
