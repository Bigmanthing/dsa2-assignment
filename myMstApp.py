import networkx as netx
import matplotlib.pyplot as matplot


# Kruskal's MST

def myMST(myGraph):
    # create graph and add the nodes
    MST = netx.Graph()
    MST.add_nodes_from(myGraph.nodes())
    
    # edges sorted by weight    
    myEdges = list(myGraph.edges(data=True))
    myEdges.sort(key=lambda edge: edge[2]["weight"])

    print("\nBuilding Minimum Spanning Tree")

    # ensure that no loops are present
    for a, b, data in myEdges:

        weight = data["weight"]

        if not netx.has_path(MST, a, b):

            MST.add_edge(a, b, weight=weight)
            print("Adding", a, "-", b, "Weight:", weight)

        else:
            print("Skipping", a, "-", b, "because of a loop")

        if MST.number_of_edges() == myGraph.number_of_nodes() -1:
            break

    return MST


# Display original graph before apply MST algorithm
def display_original_graph(myGraph, MST)

        
