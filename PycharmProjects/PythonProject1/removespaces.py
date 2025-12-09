s=input("enter any string:")

re=""
i=0
while i<len(s):
    if s[i]!=" ":
        re=re+s[i]
    i=i+1
print(re)