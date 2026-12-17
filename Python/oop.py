class Student:
    
    #default constructor
    def __init__(self):
        pass

    #parametrized constructor 
    def __init__(self,fullname,marks):
        self.name = fullname
        self.marks = marks
        print("adding new student")

    #methods
    def greet(self):
        print("Good AfterNoon")    

s1= Student("Dhiraj",98)
print(s1.name,s1.marks)

s2= Student("Aryan",78)
print(s2.name,s2.marks)

s1.greet()


""" Question :: create Account class with 2 attributes - balance and
account no. create methods for debit, credit and 
printing balance.  """

class Account():
    
    def __init__(self,balance,account_no):
        self.balance = balance
        self.account_no = account_no

    def debit(self,amount):
        self.balance -= amount
        print("Rs",amount,"was debited")
        print("Total Balance =",self.displayBalance())

    def credit(self,amount):
        self.balance += amount
        print("Rs",amount,"was credited")
        print("Total Balance =",self.displayBalance())

    def displayBalance(self):
        return self.balance    


ac1 = Account(10000,1234)
ac1.displayBalance()
ac1.debit(2000)
ac1.credit(1000)


class D():
    __name = 'hello'

d1 = D()
print(d1._D__name)
