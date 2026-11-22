import networkx as nx
import matplotlib.pyplot as plt
import random

# Rede aleatória
G = nx.erdos_renyi_graph(50, 0.8)

# Estados dos nós
estado = {}

for node in G.nodes():
    estado[node] = "normal"

# Nó inicial infectado
inicio = random.choice(list(G.nodes()))
estado[inicio] = "prion"

plt.ion()

while True:

    novo_estado = estado.copy()

    # propagação
    for node in G.nodes():

        if estado[node] == "prion":

            for vizinho in G.neighbors(node):

                if estado[vizinho] == "normal":

                    if random.random() < 1:
                        novo_estado[vizinho] = "prion"

    estado = novo_estado

    # cores
    cores = []

    for node in G.nodes():
        if estado[node] == "normal":
            cores.append("blue")
        else:
            cores.append("red")

    # limpa a figura atual
    plt.clf()

    nx.draw(
        G,
        node_color=cores,
        with_labels=False
    )

    plt.pause(0.5)

    # condição de parada
    if all(estado[n] == "prion" for n in G.nodes()):
        plt.close('all')
        break

plt.ioff()

# salva a rede
nx.write_gexf(G, "rede_prion.gexf")