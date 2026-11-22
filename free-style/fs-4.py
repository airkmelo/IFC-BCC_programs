import math
import tkinter as tk

# Configurações da tela
LARGURA, ALTURA = 1980,1280
G = 9.8  # Constante gravitacional fictícia


class Corpo:

  def __init__(self, canvas, x, y, massa, raio, cor, vx=0, vy=0):
    self.canvas = canvas
    self.x = x
    self.y = y
    self.massa = massa
    self.raio = raio
    self.vx = vx
    self.vy = vy
    self.id = canvas.create_oval(
        x - raio, y - raio, x + raio, y + raio, fill=cor, outline=""
    )

  def calcular_gravidade(self, outros_corpos):
    # Calcula a atração de todos os outros corpos sobre este
    for outro in outros_corpos:
      if outro == self:
        continue

      dx = outro.x - self.x
      dy = outro.y - self.y
      distancia = math.hypot(dx, dy)

      # Evita divisão por zero se houver colisão extrema
      if distancia < 5:
        continue

      # Lei da Gravitação de Newton: F = (G * m1 * m2) / d^2
      forca = (G * self.massa * outro.massa) / (distancia**2)

      # Aceleração: A = F / m
      ax = forca * (dx / distancia) / self.massa
      ay = forca * (dy / distancia) / self.massa

      # Aplica a aceleração na velocidade deste corpo
      self.vx += ax
      self.vy += ay

  def mover(self):
    # Atualiza a posição com base na velocidade acumulada
    self.x += self.vx
    self.y += self.vy
    self.canvas.moveto(self.id, self.x - self.raio, self.y - self.raio)


# Inicialização da janela
janela = tk.Tk()
janela.title("Simulador Gravitacional de 3 Corpos")
canvas = tk.Canvas(janela, width=LARGURA, height=ALTURA, bg="#050510")
canvas.pack()

# Criando a lista de corpos celestes (X, Y, Massa, Raio, Cor, VX, VY)


## teste 04: ta tudo errado a gravidade é um problema pros tres corpos

## teste 05: talvez aumentar a massa do sol nao resolva a instabilidade do sistema 

## teste 06: a gravidade estava menor mais a aceleração descontrolada, tomou conta dos corpos menores
## teste07: gravidade irrealist@ obviamente, ficou um pouquinho mais controlado

corpos = [
    # 1. Sol (Centro, muito pesado, levemente afetado pelos outros)
    Corpo(canvas, 400, 300, massa=200, raio=20, cor="yellow", vx=0, vy=0), ## feito/completo
    # 2. Planeta (Orbitando o Sol)
    Corpo(canvas, 400, 700, massa=15, raio=10, cor="#00bfff", vx=5, vy=0), ##Ajustes na massa
    # 3. Lua (Orbitando o Planeta - note a velocidade VX maior para orbitar o planeta)
    Corpo(canvas, 400, 780, massa=12, raio=1, cor="white", vx=5, vy=0),
    #4. Black Hole
    #Corpo(canvas, 900, 900, massa=100, raio= 5, cor="red", vx=2, vy=0),
]


def simular():
  # Passo 1: Todos calculam suas novas velocidades primeiro (essencial para a física dar certo)
  for corpo in corpos:
    corpo.calcular_gravidade(corpos)

  # Passo 2: Todos se movem de fato para a nova posição
  for corpo in corpos:
    corpo.mover()

  # Repete o ciclo (~60 FPS)
  janela.after(16, simular)


# Inicia a simulação
simular()
janela.mainloop()
