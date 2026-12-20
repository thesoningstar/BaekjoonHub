word = input()
length = len(word)

flag = False

for i in range(length//2):
   if word[i] == word[-1-i]:
       pass
   else:
       flag = True
if flag == True:
    print("false")
else:
    print("true")