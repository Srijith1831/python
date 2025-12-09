datausage=int(input("enter your datausage:"))
if datausage<50:
    print("low usage")
elif datausage>51 and datausage<80:
    print("moderate usage")
elif datausage>81 and datausage<100:
    print("high usage")
else:
    print("limit exceeded please recharge")