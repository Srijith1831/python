balance=10000
minimum_balance=1000
amount=int(input("WITHDRAWAL?"))
if amount < 0:
    print("INVALID WITHDRAWAL")
elif amount > balance-minimum_balance:
    print("minimum balance not maintained")
else:
    print("withdrawal allowed")
    print("balance:",balance-amount)