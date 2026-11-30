#Task 2- Returning a graph 
from main import Edge
from main import Graph

def check_triples(list_triples):

    graph = Graph()

    for edge in list_triples:

        edge = Edge()

        if not isinstance(edge[0],str):
            raise TypeError("v1 must be a string!")
        
        elif not isinstance(edge[1],str):
            raise TypeError("v2 must be a string!")
        
        elif not isinstance(edge[2],(int,float)):
            raise ValueError("w must be a number!")
        
        else:
            graph.add_edge(edge)

    return graph
              
        
list_triples = [("A","C",1),("B","C",2),("C","D",3)]    
check_triples(list_triples)



#Task 3 - Reading triples from Json files

# import json

# def read_json_files(json_file):

#     with open(json_file,"r") as data:
#         graph = json.load(data)

#         for triple in graph:
#             if len(triple) != 3:
#                 print("Triple must have only 2 vertices and a weight!")
            
#     print(f"Graph from json file : {graph}") 
            
                   
# json_file = "Data/graph_1.jsn"
# read_json_files(json_file)
