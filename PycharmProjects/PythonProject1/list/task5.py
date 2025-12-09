list=[2,2,3,3,3,4]
check=[]
for n in list:
    if n not in check:
        print(n,":",list.count(n))
        check.append(n)
