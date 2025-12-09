bill_amount=int(input("enter bill amount"))
if bill_amount<500:
    print("bill amount :",bill_amount)
elif bill_amount>500 and bill_amount<1000:
    discount=bill_amount -(bill_amount*0.05)
    print("bill amount :",discount)
else :
    discount=bill_amount -(bill_amount*0.1)
    print("bill amount :",discount)
