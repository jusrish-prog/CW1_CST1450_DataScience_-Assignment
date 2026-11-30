#Task 2- Returning a graph 

from main import Graph


def list_triples():

    graph = Graph()
    
    for edge in list_triples:
        if not isinstance(edge[0],str):
            raise TypeError("Vertex 1 should be a string!")

        elif not isinstance(edge[1],str):
            raise TypeError("Vertex 2 should be a string!")
        
        elif not isinstance(edge[2],(int,float)):
            raise TypeError("Weight should be a number!")
        
        else:
            graph.add_edge(edge)

    return graph 
 
list_triples = [("A","B",2),("C","D",3)]
graph = Graph()


#Task 3 - Reading triples from Json files
import json

def read_json_files(json_files):

    for json_file in json_files:

        with open(json_file,"r") as data:
            graph = json.load(data)

    print(f"Graph from json file : {graph}") 

json_files = ["Data/graph_1.jsn"]
read_json_files(json_files)
