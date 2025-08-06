from bank_accounts import *

Safwan = BankAccount(1000, "Safwan")
Abrar = BankAccount(2000, "Abrar")

Safwan.getBalance()
Abrar.getBalance()

Abrar.deposit(500)

Safwan.withdraw(10000)
Safwan.withdraw(10)

Safwan.transfer(10000, Abrar)
Safwan.transfer(100, Abrar)

Mohib = InterestRewardsAcct(1000, "Mohib")

Mohib.getBalance()
Mohib.deposit(100)

Mohib.transfer(100, Safwan)

Aliyan = SavingsAcct(1000, "Aliyan")
Aliyan.getBalance()
Aliyan.deposit(100)

Aliyan.transfer(1000, Abrar)