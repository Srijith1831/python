mark=int(input("Enter Mark:"))
attendance=int(input("Enter Attendance:"))
if (mark >= 90 and mark <= 100) and (attendance >= 95 and attendance <= 100):
    print("FULL SCHOLARSHIP")
elif (mark>=80 and mark<90) and (attendance>=90):print("PARTIAL SCHOLARSHIP")
elif (mark>=70 and mark<80) and (attendance>=85):
        print("MAY BE ELIGIBLE")
else:
    print("NO SCHOLARSHIP")
