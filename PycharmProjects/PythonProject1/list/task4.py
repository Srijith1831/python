list=[1,2,4,6,7,10]
for n in range(list[0], list[-1] + 1):
    if n not in list:
        print(n)