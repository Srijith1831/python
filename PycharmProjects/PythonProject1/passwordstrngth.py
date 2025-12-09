p = input("Enter password: ")
alpha = False
digit = False
special = False
for ch in p:
    if ch.isalpha():
        alpha = True
    elif ch.isdigit():
        digit = True
    else:
        special = True
if alpha and digit and special:
    print("strong")
elif alpha and digit:
    print("moderate")
elif alpha:
    print("weak")
elif digit:
    print("very weak")
else:
    print("invalid")
