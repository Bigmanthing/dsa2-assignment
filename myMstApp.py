import networkx as netx
import matplotlib.pyplot as matplot


# Kruskal's MST

def MyMinimumSpanningTree(myGraph):
    # create graph and add the nodes
    MST = netx.Graph()
    MST.add_nodes_from(myGraph.nodes())
    
    # edges sorted by weight    
    myEdges = list(myGraph.edges(data=True))
    myEdges.sort(key=lambda edge: edge[2]["weight"])

    print("\nBuilding Minimum Spanning Tree")

    # ensure that no cycles are present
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


# Display graphs
def display_original_graph(myGraph, MST, title):

    nodePosition = netx.spring_layout(myGraph, seed=42)

    matplot.figure(figsize=(12,5))

    # display original
    matplot.subplot(1, 2, 1)

    netx.draw(myGraph, nodePosition, with_labels=True, node_color="lightblue", node_size=800)

    weights = netx.get_edge_attributes(myGraph, "weight")
    netx.draw_networkx_edge_labels(myGraph, nodePosition, edge_labels=weights)

    matplot.title(title + " - Original Graph")

    # display MST graph
    matplot.subplot(1, 2, 2)

    netx.draw(MST, nodePosition, with_labels=True, node_color="lightgreen", node_size=800)
                   
    weights = netx.get_edge_attributes(MST, "weight")
    netx.draw_networkx_edge_labels(MST, nodePosition, edge_labels=weights)

    matplot.title(title + " - MST")

    matplot.tight_layout()
    matplot.show()
        

# Graph 1 with 6 nodes and 11 edges
myGraph1 = netx.Graph()

myGraph1.add_weighted_edges_from([("A", "B", 4),
    ("A", "C", 2),
    ("A", "D", 7),
    ("B", "C", 1),
    ("B", "D", 5),
    ("B", "E", 8),
    ("C", "D", 3),
    ("C", "E", 10),
    ("C", "F", 9),
    ("D", "E", 6),
    ("E", "F", 2)])

# Graph 2 with 5 nodes and 8 edges
myGraph2 = netx.Graph()

myGraph2.add_weighted_edges_from([("A", "B", 5),
    ("A", "C", 3),
    ("A", "D", 8),
    ("B", "C", 2),
    ("B", "E", 7),
    ("C", "D", 4),
    ("C", "E", 6),
    ("D", "E", 1)])

#Graph 3 with 7 nodes and 12 edges
myGraph3 = netx.Graph()

myGraph3.add_weighted_edges_from([("A", "B", 6),
    ("A", "C", 2),
    ("A", "D", 9),
    ("B", "C", 4),
    ("B", "E", 7),
    ("C", "D", 3),
    ("C", "F", 8),
    ("D", "F", 5),
    ("D", "G", 10),
    ("E", "F", 1),
    ("E", "G", 11),
    ("F", "G", 2)])


# Display all three graphs
graphs = [myGraph1, myGraph2, myGraph3]

for i in range(3):
    Graph = graphs[i]

    print("\n")
    print("GRAPH", i + 1)
    print("\n")

    print("Number of Nodes:", Graph.number_of_nodes())
    print("Number of Edges:", Graph.number_of_edges())

    if netx.is_connected(Graph):

        MST = MyMinimumSpanningTree(Graph)
        print("Number if MST edges:", MST.number_of_edges())
        print("Total weight:", MST.size(weight="weight"))

        display_original_graph(Graph, MST, "Graph" + str(i + 1))

    else:
        print("This is not a connected graph")
        
        
                   
                   



























    

        
