cart=["milk","bread","eggs"]
a="a"
while(True):
    str = input("enter string:")
    if a in str:
        cart.append(str)
        print(cart)
    else:
        break
print(cart)