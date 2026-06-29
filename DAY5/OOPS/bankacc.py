class bankacc:
    #constructor
    def __init__(self,balance,name):
        self.name=name
    #getters
        self.__balance=balance
    def get_balance(self):
        return self.__balance
    #setters
    def set_balance(self,amount):
        if amount>0:
            self.__balance+=amount
        else:
            print("invalid")                
account=bankacc(500,"bavith")
print(account.get_balance())
account.set_balance(500)
print("total",account.get_balance())