num1=int(input("enter a number"))
num2=int(input("enter a number"))
option=  input("enter a option add,sub,mul,div:")
addition=num1+num2
subtraction=num1-num2
multiplication=num1*num2
division=num1/num2
if option == "add":
    print(addition)
elif option == "sub":
        print(subtraction)
elif option == "mul":
        print(multiplication)
elif option == "div":
        print(division)
else:
    print("inbvalid option")
