#shape_of_my_heart-backstreetboys

x = int(input())
y = []
while x != 0:

    y.append(x)
    x = int(input())
y.sort()

p=["a"]
p = p*len(y)
x=1
for i in y:
    p[-x]=i
    x+=1
print(p)
