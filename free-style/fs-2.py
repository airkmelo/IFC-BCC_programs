import tkinter as tk

# Configuração da janela
janela = tk.Tk()
janela.title("Gravidade com Tkinter")
canvas = tk.Canvas(janela, width=600, height=400, bg="black")
canvas.pack()

# Criar a bola (x1, y1, x2, y2)
bola = canvas.create_oval(280, 50, 320, 90, fill="cyan")

# Variáveis da física
velocidade_y = 0
gravidade = 0.2
amortecimento = -0.75  # Perda de energia ao quicar


def atualizar_fisica():
  global velocidade_y

  # Aplica a gravidade na velocidade
  velocidade_y += gravidade

  # Move a bola apenas no eixo Y
  canvas.move(bola, 0, velocidade_y)

  # Pega a posição atual da bola [x1, y1, x2, y2]
  pos = canvas.coords(bola)

  # Verifica se bateu no chão (altura do canvas é 400)
  if pos[3] >= 400:
    # Corrige a posição para não passar do chão
    canvas.move(bola, 0, 400 - pos[3])
    # Inverte a direção e reduz a velocidade (quique)
    velocidade_y *= amortecimento

  # Repete esta função a cada 16 milissegundos (~60 FPS)
  janela.after(16, atualizar_fisica)


# Inicia a simulação
atualizar_fisica()
janela.mainloop()
