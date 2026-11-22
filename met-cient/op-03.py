import networkx as nx      # cria e manipula grafos
import matplotlib.pyplot as plt
import numpy as np
import random



import networkx as nx
import matplotlib.pyplot as plt
import random

# cria rede de proteínas
G = nx.erdos_renyi_graph(50,0.08)

# todas começam normais
estado = {node:"normal" for node in G.nodes()}

# proteína inicial infectada
inicio = random.choice(list(G.nodes()))
estado[inicio] = "prion"

for t in range(10):

    novo_estado = estado.copy()

    for node in G.nodes():

        if estado[node] == "prion":

            for vizinho in G.neighbors(node):

                if estado[vizinho] == "normal":

                    if random.random() < 0.3:
                        novo_estado[vizinho]="prion"

    estado = novo_estado

cores=[]

for node in G.nodes():

    if estado[node]=="normal":
        cores.append("blue")

    else:
        cores.append("red")

nx.draw(
    G,
    node_color=cores,
    with_labels=False
)

plt.show()