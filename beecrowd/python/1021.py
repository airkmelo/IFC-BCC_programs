c = float(input())
c = c *100
c100 = c //10000
r = c % 10000
c50 = r //5000
r1 = r%5000
c20 = r1// 2000
r2 = r1%2000
c10 = r2//1000
r3 = r2%1000
c5 = r3//500
r4 = r3%500
c2 = r4//200

r5 = r4%200
c1 = r5//100
r10 = r5%100
c05= r10//50
r6 = r10%50
c025=r6//25
r7 = r6%25
c01= r7//10
r8 = r7%10
c005= r8//5
r9 = r8%5
c001= r9//1
print("NOTAS:")
print(int(c100), "nota(s) de R$ 100.00")
print(int(c50), "nota(s) de R$ 50.00")
print(int(c20), "nota(s) de R$ 20.00")
print(int(c10), "nota(s) de R$ 10.00")
print(int(c5), "nota(s) de R$ 5.00")
print(int(c2), "nota(s) de R$ 2.00")
print("MOEDAS:")
print(int(c1), "moeda(s) de R$ 1.00")
print(int(c05), "moeda(s) de R$ 0.50")
print(int(c025), "moeda(s) de R$ 0.25")
print(int(c01), "moeda(s) de R$ 0.10")
print(int(c005), "moeda(s) de R$ 0.05")
print(int(c001), "moeda(s) de R$ 0.01")