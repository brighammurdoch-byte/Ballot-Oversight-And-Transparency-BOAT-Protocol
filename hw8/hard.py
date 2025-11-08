# #Import libraries
import networkx as nx

#Count the nodes greater than 5.
def count_nodes(graph):
    count = 0
    for node in graph.nodes():
        if node > 5:
            count += 1
    
    return print("The number of nodes is " + str(count))

# Create graph
our_nodes = [5,2,7,9,12,15,3,4]
our_edges = [(5,3),(2,7),(2,9),(9,12),(12,15),(15,9),(15,3),(15,4)] #Example edges if desired
our_graph = nx.DiGraph()
our_graph.add_nodes_from(our_nodes)
our_graph.add_edges_from(our_edges)

#Call function
count_nodes(our_graph)