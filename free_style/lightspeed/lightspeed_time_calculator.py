bib = {"l_p": "light speed", "l_p_t": "light speed time", "y_t": "light speed, your time", "t_t": "time type", "x": "Valor final de porcetagem", "dilt": "dilatacao temporal interna"}

l_p = 300_000_000

## l_p esta em m/s²
print(60*60)
print("__Qual sua velocidade em relação a luz?__")

l_p_t = float(input("Insira o tempo que a velocidade da luz leva para percorrer na distância da sua preferencia: "))
y_t = float(input("Insira o seu tempo para percorrer a mesma distância(sendo observador externo): "))

x = 10000*(l_p_t/y_t)
x = x//1
x = x/100
print(f"{x:.2f}% da velocidade da luz")
dilt1 = 1/round((abs(1 - ((((x/100)*l_p)**2)/(l_p)**2)))**(1/2),7)

dilt2 = y_t/dilt1

print(f"Tempo relativo a você: {dilt2:.2f} unidades temporais")