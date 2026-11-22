import numpy as np
import matplotlib.pyplot as plt

# Parâmetros
N = 1000          # população
beta = 1       # taxa de infecção
gamma = 0     # taxa de recuperação
dias = 20

# Estado inicial
S = [999]
I = [1]
R = [0]

# Simulação
for t in range(dias):

    novos_infectados = beta * S[-1] * I[-1] / N
    novos_recuperados = gamma * I[-1]

    S.append(S[-1] - novos_infectados)
    I.append(I[-1] + novos_infectados - novos_recuperados)
    R.append(R[-1] + novos_recuperados)

# Plot
plt.figure(figsize=(10,5))

plt.plot(S, label="Suscetíveis")
plt.plot(I, label="Infectados")
plt.plot(R, label="Recuperados")

plt.xlabel("Dias")
plt.ylabel("Pessoas")
plt.title("Simulação Epidemiológica SIR")

plt.legend()
plt.show()