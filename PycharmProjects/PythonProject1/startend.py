s=input("enter a string")
c=s[0]
if s.startswith(c) == s.endswith(c):
    print("same character")
else:
    print("different character")
