base_salary=50000
leave=int(input("Enter the leave:"))
performance=int(input("Enter the performance:"))
if (leave > 5):
    base_salary = base_salary-500
else:
    print("Not enough salary")

if (performance>=90):
    print("NO Deduction")
elif(performance>=75):
    base_salary=base_salary *0.02
else:
    base_salary = base_salary *0.05

print("final salary",base_salary)