correct_pin="1234"
attempt=1
while attempt <= 3:
    pin=input("Enter Pin: ")
    if pin == correct_pin:
        print("payment successful")
        break
    else:
        print("wrong pin")
        attempt += 1
    if attempt > 3:
        print("transaction failed")


