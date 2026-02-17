gender=input("please enter your gender:")
age=int(input("please enter your age:"))
choice=input("please enter your choice married or unmarried:")
if gender=="male":
    if age>=30 and choice =="married":
        print("Man driver is insuranced ")
    else:
        print("Man driver is not insuranced ")

else:
    if age>=25 and choice=="married":
        print("Women driver is insuranced")
    else:
        print("Women druver is not insuranced ")
