#ATSM-Alg-042-Ex-07
pi = 3
for i in range(1, 16):
    print(f"{i} {pi:.{i-1}f}")
    pi = pi  + (4*((-1)**(i+1)))/((2*i)*(i*2 +1)*(i*2 + 2))