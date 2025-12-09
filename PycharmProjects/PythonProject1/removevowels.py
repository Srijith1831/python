s = input("Enter any string: ")

result = ""
i = 0

while i < len(s):
    if s[i] not in "aeiouAEIOU":
        result += s[i]
    i += 1

print(result)