import gzip
import networkx as nx
import matplotlib.pyplot as plt

# ---------- arquivos ----------

arquivo_alias = "9606.protein.aliases.v12.0.txt.gz"
arquivo_links = "9606.protein.links.full.v12.0.txt.gz"

# ---------- encontrar STRING ID do PRNP ----------

prnp_id = None

with gzip.open(
    arquivo_alias,
    "rt",
    encoding="utf-8",
    errors="ignore"
) as f:

    next(f)

    for linha in f:

        campos = linha.strip().split("\t")

        if len(campos) >= 2:

            string_id = campos[0]
            alias = campos[1]

            if alias.upper() == "PRNP":

                prnp_id = string_id
                print("PRNP encontrado:", prnp_id)
                break

if prnp_id is None:
    raise Exception("PRNP não encontrado.")

# ---------- construir sub-rede do PRNP ----------

G = nx.Graph()

with gzip.open(
    arquivo_links,
    "rt",
    encoding="utf-8",
    errors="ignore"
) as f:

    next(f)

    for linha in f:

        campos = linha.strip().split()

        if len(campos) < 3:
            continue

        p1 = campos[0]
        p2 = campos[1]

        score = int(campos[-1])

        # manter só interações do PRNP
        if prnp_id in (p1, p2):

            # filtro de confiança
            if score > 700:

                G.add_edge(
                    p1,
                    p2,
                    weight=score
                )

# ---------- estatísticas ----------

print("Nós:", G.number_of_nodes())
print("Arestas:", G.number_of_edges())

# ---------- visualização ----------

plt.figure(figsize=(10,10))

nx.draw(
    G,
    with_labels=True,
    node_color="red",
    node_size=600,
    font_size=8
)

plt.show()


nx.write_gexf(
    G,
    "prion_network.gexf"
)

print("Arquivo salvo: prion_network.gexf")