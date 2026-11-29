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
#importing json.

def read_json_files(json_files):
#Creating function to read json files.                      

   for i, json_file in enumerate(json_files,start = 1):
#for loop with enumerate - allows us to loop through json files while keeping track of index. 
#  
       with open(json_file,"r") as data:
#reading json file - "r" stands for read and we assign it to variable data.  
#          
           graph = json.load(data)
#
           print(f"Graph{i} = {graph}\n")
#printing graph - output printed on different lines with increasing index.     

json_files = ["Data_json_files/graph_1.jsn"]
#creating the list of json files to be used - (Data_json_files is folder where json files are stored.)

read_json_files(json_files)
#calling function to read json files.