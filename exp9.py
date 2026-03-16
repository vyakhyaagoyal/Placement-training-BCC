name = "prashant"

vowel = 0
consonent = 0

for i in name:
    # print(i)
    if (i == "a" or i == "e" or i == "i" or i == "o" or i == "u"):
       vowel = vowel + 1
    else:
        consonent = consonent + 1

print("vowel=", vowel)
print("consonent=", consonent)

chars=[]

for i in name:
    if i not in chars:
        chars.append(i)

for i in chars:
    print(i)