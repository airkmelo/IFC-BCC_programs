"""
p1 = input()
p2 = input()

l1 = p1.split()
l2 = p2.split()

x1 = float(l1[0])
y1 = float(l1[1])
x2 = float(l2[0])
y2 = float(l2[1])

d = ((x2-x1)**2 + (y2-y1)**2)**0.5

print(f"{d:.4f}")
"""
"""
k = int(input())

print(k*2, "minutos")
"""
"""
h = int(input())
v = int(input())

x = h*v/12

print(f"{x:.3f}")
"""

"""
t = int(input())

hr = t//365
r = t%365
min = r // 30
r2 = r %30
seg = r2//1

print(f"{hr} ano(s)")
print(f"{min} mes(es)")
print(f"{seg} dia(s)")
"""

c = float(input())

c100 = c //100
r = c % 100
c50 = r //50
r1 = r%50
c20 = r1// 20
r2 = r1%20
c10 = r2//10
r3 = r2%10
c5 = r3//5
r4 = r3%5
c2 = r4//2

r5 = r4%2
c1 = r5//1
r10 = c1%0.5
c05= r10//0.5
r6 = c05%0.5
c025=r6//0.25
r7 = c025%0.25
c01= r7//0.10
r8 = c01%0.1
c005= r8//0.05
r9 = r8%0.05
c001= r9

print(c)
print(c100, "nota(s) de R$ 100.00")
print(c50, "nota(s) de R$ 50.00")
print(c20, "nota(s) de R$ 20.00")
print(c10, "nota(s) de R$ 10.00")
print(c5, "nota(s) de R$ 5.00")
print(c2, "nota(s) de R$ 2.00")
print("MOEDAS:")
print(c1, "moeda(s) de R$ 1.00")
print(c05, "moeda(s) de R$ 0.50")
print(c025, "moeda(s) de R$ 0.25")
print(c01, "moeda(s) de R$ 0.10")
print(c005, "moeda(s) de R$ 0.05")
print(c001, "moeda(s) de R$ 0.01")
