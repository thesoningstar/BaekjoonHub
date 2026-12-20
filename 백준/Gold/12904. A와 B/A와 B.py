st1 = input()
st2 = input()


while st1 != st2 and len(st2)!=0:

    if st2[-1] == "A":
        st2 = st2[:-1]
    elif st2[-1] == "B":
        st2 = st2[:-1]
        st2= st2[::-1]

if st1 == st2:
    print(1)
else:
    print(0)
