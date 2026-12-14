a = {"a":1, "b":2, "c":3}
ba = input()
a["a"]=ba

for i, j in a.items():
    print(i,j)

for i in a.values():
    print(i)