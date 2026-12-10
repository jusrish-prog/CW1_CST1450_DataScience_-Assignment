# This is main_2.py, which contains Task 2 and Task 3

#Task 2- Returning a graph 

from main import Edge             #Importing classes Edge and Graph from main.py.
from main import Graph


def check_triples(list_triples):  #Creating function to take a list of triples.

    graph = Graph()               #Creating a graph object. Done outside loop to prevent a new object to be created every time code runs.

    for edge in list_triples:     #Looping through the list of triples.

        if len(edge) != 3:                                     #Checking length of triple and raising error if incorrect.
            raise ValueError("An edge must have 3 elements!")

        elif not isinstance(edge[0],str):                      #Checking whether vertex 1 is string and raising error if incorrect.
            raise TypeError("vertex 1 must be a string!")
        
        elif not isinstance(edge[1],str):                      #Checking whether vertex 2 is a string and raising error if incorrect.
            raise TypeError("vertex 2 must be a string!")
        
        elif not isinstance(edge[2],(int,float)):              #Checking whether weight is a number and raising error if incorrect.
            raise ValueError("weight must be a number!")
    
        else:
            edge_object = Edge(edge[0],edge[1],edge[2])  #edge object is created and assigned values for vertex 1, vertex 2 and weight.
            graph.add_edge(edge_object)                  #Adding edge object to graph.edges list(Defined in main.py).

    return graph                                         #Returning graph object.
        
list_triples = [("A","C",1),("B","C",2),("C","D",3)]     #Creating a list of triples.

graph = check_triples(list_triples)                      #Function call assigned to variable 'graph'.
result_Task2 = []                                        #Creating list to store result of Task 2.

for edge in graph.edges:                                             #Looping through each edge in graph.edges list.
    result_Task2.append([edge.vertex_1, edge.vertex_2, edge.weight]) #Adding edges to list.we use edges.attribute to be able to see printed output. 

print(f"Graph from task 2: {result_Task2}")                          #Priting Graph.


#Task 3 - Reading triples from Json files

import json                                             #Importing json to work with json files.

def read_json_files(json_file):                         #Defining function to read a json file.

    with open(json_file,"r") as data:                   #Reading json file.
        graph = json.load(data)                         #Loading json file(its contents assigned to a variable).

        for triple in graph:                            #Looping through each triple in json file.
            
            if len(triple) != 3:                                         #Checking if length of each triple and raising error if incorrect.
                print("Triple must have only 2 vertices and a weight!")

            elif not isinstance(triple[0],str):                          #Checking whether vertex 1 is a string and raising error if incorrect.
                raise TypeError("vertex 1 must be a string!")
                    
            elif not isinstance(triple[1],str):                          #Checking whether vertex 2 is a string and raising error if incorrect.
                raise TypeError("vertex 2 must be a string!")

            elif triple[0] == triple[1]:                                 #Checking whether vertex 1 and vertex 2 are different and raising error if incorrect.
                raise ValueError("vertex 1 and vertex 2 must be different!")
                    
            elif not isinstance(triple[2],(int,float)):                  #Checking whether weight is a number and raising error if incorrect.
                raise ValueError("weight must be a number!")

            elif triple[2] <= 0:                                         #Checking whether weight is greater than zero and raising error if incorrect.
                raise ValueError("weight must be greater than zero!")
            
    return graph                                        #Returning graph

if __name__ == "__main__":   

    json_file = "Data/graph_1.jsn"                          #Chosen json file assigned to variable.

    graph = read_json_files(json_file)                      #Function call assigned to variable 'graph'.
    result = []                                             #Creating a result list.

    for triple in graph:                                    #Looping through each triple in json file.
        result.append(triple)                               #Adding each triple to result list.

    print(f"\nGraph from Json file : {result}")             #Printing graph from json file.
