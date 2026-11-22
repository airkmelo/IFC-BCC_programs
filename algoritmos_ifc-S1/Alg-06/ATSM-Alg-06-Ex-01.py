#i_want_it_that_way-backstreetboys

x = int(input())
y = []
while x != 0:

    y.append(x)
    x = int(input())
y.sort()
for k in y:
    print(k)