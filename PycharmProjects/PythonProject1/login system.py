users=["ak","vj","ks","ys"]
password\
    =["123","456","789","101"]
name=input("enter your name")
password=input("enter your password")
if name in users and password in password:
    print("login success")
else:
    print("login fail")