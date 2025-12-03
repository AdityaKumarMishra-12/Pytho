class bankaccount():
    def __init__(self,name,age,acc_no,IFSC): #Constructor
        self.name=name
        self.age=age
        self.acc_no=acc_no
        self.IFSC=IFSC
        print("Account Created")

    def details(self):
        print("Name of the holder= ",self.name)
        print("Age of the holder= ",self.age)
        print("Account no. is= ",self.acc_no)
        print("IFSC Code is= ",self.IFSC)

p1=bankaccount("Aditya","18","12345678119","UBIN00112384")
p2=bankaccount("asdfghjk","19","1234567898765","UBIN0012345678")
# p3=bankaccount() this will create an error because without initialising the constructor, the code will not work

p1.details()
p2.details()
# p3.details()
