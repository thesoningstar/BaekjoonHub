n = input()

dict = {"0" : "000", "1" : "001" , "2" : "010" , "3" : '011',"4" : "100", "5":"101", "6" : "110" , "7" : "111"}

f = False
if n == "0":
    print("0")
else:
    for i in n:
        if not f:
            if i == "1":
                print("1",end ="")
            elif i == "2":
                print("10",end="")
            elif i == "3":
                print("11",end="")
            else:
                print(dict[i],end="")
            f = True
        else:
            print(dict[i],end="")