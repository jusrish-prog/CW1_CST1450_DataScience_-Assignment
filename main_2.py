#Task 2- Returning a graph 

from main import Edge
from main import Graph


def check_triples(list_triples):

    graph = Graph()

    for edge in list_triples:

        if len(edge) != 3:
            raise ValueError("An edge must have 3 elements!")

        elif not isinstance(edge[0],str):
            raise TypeError("vertex 1 must be a string!")
        
        elif not isinstance(edge[1],str):
            raise TypeError("vertex 2 must be a string!")
        
        elif not isinstance(edge[2],(int,float)):
            raise ValueError("weight must be a number!")
    
        else:
            edge_object = Edge(edge[0],edge[1],edge[2])
            graph.add_edge(edge_object)

    return graph
        
list_triples = [("A","C",1),("B","C",2),("C","D",3)]  

graph = check_triples(list_triples)
for edge in graph.edges:
    print([[edge.vertex_1,edge.vertex_2,edge.weight]])



#Task 3 - Reading triples from Json files

import json

def read_json_files(json_file):

    with open(json_file,"r") as data:
        graph = json.load(data)

        for triple in graph:
            if len(triple) != 3:
                print("Triple must have only 2 vertices and a weight!")

            elif not isinstance(triple[0],str):
                raise TypeError("vertex 1 must be a string!")
                    
            elif not isinstance(triple[1],str):
                raise TypeError("vertex 2 must be a string!")
                    
            elif not isinstance(triple[2],(int,float)):
                raise ValueError("weight must be a number!")

            elif triple[2] <= 0:
                raise ValueError("weight must be greater than zero!")
            
    return graph 
                   
json_file = "Data/graph_1.jsn"
graph = read_json_files(json_file)
for triple in graph:
    print([[triple[0], triple[1], triple[2]]])