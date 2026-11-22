import networkx as nx
import random

G = nx.erdos_renyi_graph(50,0.08)

infectados = {0}

for passo in range(20):

    novos = set()

    for pessoa in infectados:
        for vizinho in G.neighbors(pessoa):

            if random.random() < 0.25:
                novos.add(vizinho)

    infectados.update(novos)

    print("Passo", passo,
          "Infectados:", len(infectados))