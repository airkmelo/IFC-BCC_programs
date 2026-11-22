import random
x = 0 
sub1 = "AAA"
sub2 = "OOO"
t = ""
y = 0
y1 = 0
while x < 10 :
    r = random.choice("AO")
    if r == "A":
        t = t + r
        if sub1 in t :
            print(t, f"({(len(t))} sorteios)")
            x+= 1 
            y1 = len(t) + y1
            t = ""
    elif r == "O":
        t = t + r
        if sub2 in t: 
            print(t, f"({len(t)} sorteios)")
            y = len(t) + y
            x+= 1 
            t = ""

m = (y + y1) / 10
print(f"Na média, foram necessários {m:.1f} sorteios")