import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# parâmetros
k = 0.01

# sistema de equações diferenciais
def prions(t, y):
    C, S = y

    dCdt = -k*C*S
    dSdt =  k*C*S

    return [dCdt, dSdt]

# condições iniciais
C0 = 10000     # proteína normal inicial
S0 = 1         # príons iniciais

# intervalo de tempo
t_span = (0, 20)
t_eval = np.linspace(0, 20, 500)

# resolver sistema
sol = solve_ivp(
    prions,
    t_span,
    [C0, S0],
    t_eval=t_eval
)

# extrair resultados
C = sol.y[0]
S = sol.y[1]

# gráfico
plt.plot(sol.t, C, label='Proteína normal (C)')
plt.plot(sol.t, S, label='Príons (S)')

plt.xlabel('Tempo')
plt.ylabel('Quantidade')
plt.title('Modelo dinâmico de espalhamento de príons')

plt.legend()
plt.grid(True)

plt.show()