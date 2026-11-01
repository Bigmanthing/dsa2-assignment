import networkx as netx
import matplotlib.pyplot as matplot


# Kruskal's MST

def myMST(Graph):

    MST = netx.Graph()
    MST.add_nodes_from(Graph.nodes())
    
# edges sorted by weight    
    myEdges = list(Graph.edges(data=True))
    myEdges.sort(key=lambda edge: edge[2]["weight"])

    print("\nBuilding Minimum Spanning Tree")

    for u, v, data in edges:

        weight = data["weight"]

        
