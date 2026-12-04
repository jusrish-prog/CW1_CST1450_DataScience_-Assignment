#Task 6 - Using Graphs from Json files to find mst
from main import Edge
from main import Graph

import json

json_file = "Data/graph_1.jsn"
vertices = set()

graph = Graph()

with open(json_file,"r") as data:
    test = json.load(data)
    

    for edge in test:
        if not isinstance(edge[0],str):
            raise TypeError("vertex1 must be a string!")
        
        elif not isinstance(edge[1],str):
            raise TypeError("vertex2 must be a string!")
        
        elif not isinstance(edge[2],(int,float)):
            raise TypeError("Weight should be a number!(not a string)")

        elif edge[2] <= 0:
            raise ValueError("Weight should be greater than zero(0)!")

        else:
            edge = Edge(edge[0],edge[1],edge[2])
            
            graph.add_edge(edge)
        
            vertices.add(edge.vertex_1)
            vertices.add(edge.vertex_2)

if __name__ == "__main__":

    print(vertices) 

    mst_edges, total_weight_json = graph.mst()
    for edge in mst_edges:
        print(edge.vertex_1, edge.vertex_2, edge.weight)

    print(f"Total Weight of Tree for json file: {total_weight_json}")


    