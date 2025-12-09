total = 0
count = 0
while True:
    item=input("enter item(stop to end):")
    if item == "stop":
        break
    price = float(input("enter price:"))
    total += price
    count += 1
print("total is",count)
print("total bill = ",total)