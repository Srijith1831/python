word=["A","A","A","B","B","C","C","D","A","A"]
result = [word[0]]
for i in range(1, len(word)):
    if word[i] != word[i-1]:
        result.append(word[i])
print(result)
