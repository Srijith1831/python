amount=int(input("enter amount"))
membership =(input("enter membership"))
if membership == "Y":
    discount = amount*0.05
    print("discount",discount)
elif membership == "N":
    print("NO Discount")
else:
    print("Invalid input")