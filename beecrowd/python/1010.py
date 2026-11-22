#1010

l1 = input()
l2 = input()

li = l1.split()
ls = l2.split()

t1 = float(li[1])* float(li[2]) + float(ls[1])*float(ls[2])
print(f"VALOR A PAGAR: R$ {t1:.2f}")