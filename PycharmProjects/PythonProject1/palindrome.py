num=input("enter a string:")
palindrome=num[::-1]
while palindrome==num:
    print(" palindrome")
    break
else:
    print("not a palindrome")