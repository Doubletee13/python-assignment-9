import random

class BankAccount:
    promo_prize = 2000.0
    def __init__(self,name,amount,hasPromo=False,type=None, isAdmin=False,isfreeze=False):
        if hasPromo:
            amount += self.promo_prize

        self.account_name = name
        self.account_number = random.randint(100, 900)
        self.balance = amount
        self.Admin = isAdmin
        self.alert_type = type
        self.isfreeze = False

    def freeze(self):
        if self.Admin:
            self.isfreeze = True
            return "account freezed"
   
    def message(self,type):
        if self.alert_type == "SMS" or self.alert_type == "EMAIL":
            return self.alert_type
        
    
    def deposit(self,amount):
        alert = self.message(type)
        if self.freeze() != "account freezed":
            if amount > 0:
                self.balance += amount
                return f"{alert}: Credit: {amount} creditted successfully: Balance: {self.balance}"
            else:
                return f"Invalid amount {amount}"
        else:
            return self.freeze()
        
    def withdraw(self,amount):
        alert = self.message(type)
        if self.freeze() != "account freezed":
            if amount > 0:
                if self.balance >= amount:
                    self.balance -= amount
                    print(f"{alert}: Debit: {amount} debbitted successfully: Balance: {self.balance}")
                    return "Successful"
                else:
                    return "Insufficient funds"
            else:
                print("Invalid amount")
        else:
            return self.freeze()
        
    def transfer(self,recipient,amount_to_send):
        alert = self.message(type)
        if self.freeze() != "account freezed":
            transaction_info = self.withdraw(amount_to_send)
            if transaction_info == "Successful":
                recipient.deposit(amount_to_send)
                return f"{alert}: Transfer of {amount_to_send} successful: Balance: {self.balance}"
            else:
                return transaction_info
        else:
            return self.freeze()

   

Temi = BankAccount("Temitope",1000.0,True,"SMS",False)
Mimi = BankAccount("Temitope",1000.0)
#print(Temi.freeze())
#print(Temi.unFreeze())


print(Temi.deposit(1000))
print(Temi.withdraw(500))
print(Temi.transfer(Mimi,900))





