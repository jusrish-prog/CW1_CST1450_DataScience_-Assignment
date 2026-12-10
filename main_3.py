#This is main_3.py and it contains only Task 6.

#Task 6 - Using Graphs from Json files to find mst

from main import Edge                #Importing Edge and Graph classes from main.py.
from main import Graph

import json                          #Importing json to work with json files.
4
json_file = "Data/graph_4.jsn"       #Chosen json file assigned to variable.
vertices = set()                     #Creating a new set called 'vertices'.

graph = Graph()                      #Creating a graph object. Done outside loop to prevent a new object to be created every time code runs.

with open(json_file,"r") as data:    #Reading json file.
    test = json.load(data)           #Loading json file(contents assigned to variable 'test').
    

    for edge in test:                                    #Looping through each edge in json file(contents assigned to 'test').

        if not isinstance(edge[0],str):                                  #Checking whether vertex 1 in edge is a string and raising error if incorrect.
            raise TypeError("vertex1 must be a string!")
        
        elif not isinstance(edge[1],str):                                #Checking whether vertex 2 in edge is a string and raising error if incorrect.
            raise TypeError("vertex2 must be a string!")
        
        elif not isinstance(edge[2],(int,float)):                        #Checking whether weight of edge is a number and raising error if incorrect.
            raise TypeError("Weight should be a number!(not a string)")

        elif edge[2] <= 0:                                               #Checking whether weight is greater than zero and raising error if incorrect.
            raise ValueError("Weight should be greater than zero(0)!")

        else:
            edge = Edge(edge[0],edge[1],edge[2])         #Assigning values of edge to edge object.
            
            graph.add_edge(edge)                         #Adding edge to graph.edges list.
        
            vertices.add(edge.vertex_1)                  #Adding vertex 1 and vertex 2 of edge to vertices set.
            vertices.add(edge.vertex_2)

if __name__ == "__main__":                               #if __name__ == "__main__". only runs the code on this py file.(main_3)

    print(vertices)                                      #printing vertices set.

    mst_edges, total_weight_json = graph.mst()           #calling graph.mst() (Defined in main.py). Original function returns mst_edges and total_weight, so graph.mst() is assigned to these variables.

    for edge in mst_edges:                                            #Looping through each edge in mst_edges list.
        print(edge.vertex_1, edge.vertex_2, edge.weight)              #Printing contents of each edge in list.

    print(f"Total Weight of Tree for json file: {total_weight_json}") #Printing weight of mst from json file.


    