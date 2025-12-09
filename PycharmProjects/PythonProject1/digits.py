n = input("Enter any number: ")

count = 0
i = 0

while i < len(n):
    if n[i].isdigit() and int(n[i]) > 5:
        count += 1
    i += 1

print("Digits greater than 5:", count)

