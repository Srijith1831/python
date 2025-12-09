import re
text="are you ready to learn python ?"
result=re.search("python",text)
if result:
    print("match:",result.group())
else:
    print("not match")
result=re.match("are",text)
if result:
    print("match:",result.group())
else:
    print("not match")
result=re.split("\s",text)
print(result)