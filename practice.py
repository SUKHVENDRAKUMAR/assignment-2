class A:
    __name="aman"
    def __init__(self,name,age):
        self.name=name
        self.age=age
        print(self.name,self.age) 
    def show(self):
        print(self.__name)   
obj=A("sukhvendra",49)   
obj.show()         

