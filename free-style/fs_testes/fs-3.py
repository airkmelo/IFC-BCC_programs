import math
import tkinter as tk

# Configurações da tela
LARGURA, ALTURA = 800, 600
G = 9.8  # Constante gravitacional fictícia para o visual


class Corpo:

  def __init__(self, canvas, x, y, massa, raio, cor, vx=0, vy=0):
    self.canvas = canvas
    self.x = x
    self.y = y
    self.massa = massa
    self.raio = raio
    self.vx = vx
    self.vy = vy
    # Cria o círculo visual no canvas
    self.id = canvas.create_oval(
        x - raio, y - raio, x + raio, y + raio, fill=cor, outline=""
    )

  def atualizar_posicao(self, outro):
    # Distância entre os corpos
    dx = outro.x - self.x
    dy = outro.y - self.y
    distancia = math.hypot(dx, dy)

    # Evita divisão por zero se colidirem
    if distancia < 10:
      return

    # Cálculo da força gravitacional (F = G * m1 * m2 / d^2)
    forca = (G * self.massa * outro.massa) / (distancia**2)

    # Aceleração (A = F / m) apontando para o outro corpo
    ax = forca * (dx / distancia) / self.massa
    ay = forca * (dy / distancia) / self.massa

    # Atualiza a velocidade
    self.vx += ax
    self.vy += ay

    # Atualiza a posição lógica
    self.x += self.vx
    self.y += self.vy

    # Move o elemento gráfico na tela
    self.canvas.moveto(self.id, self.x - self.raio, self.y - self.raio)


# Inicialização da janela padrão do Python
janela = tk.Tk()
janela.title("Órbita Gravitacional (Tkinter)")
canvas = tk.Canvas(janela, width=LARGURA, height=ALTURA, bg="#0b0b1a")
canvas.pack()

# Criando os corpos celestes
# Sol no centro (massa grande, velocidade zero)
sol = Corpo(canvas, 400, 300, massa=1000, raio=20, cor="yellow")
# Planeta na parte superior (massa pequena, velocidade horizontal inicial)
planeta = Corpo(
    canvas, 400, 150, massa=1, raio=10, cor="#4da6ff", vx=5, vy=0
)


def simular():
  # O planeta é atraído pelo sol e atualiza sua posição
  planeta.atualizar_posicao(sol)

  # Repete o ciclo a cada 16 milissegundos (~60 quadros por segundo)
  janela.after(16, simular)


# Inicia o loop da animação
simular()
janela.mainloop()
