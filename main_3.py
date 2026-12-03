#Task 6 - Using Graphs from Json files to find mst
from main import Edge
from main import Graph

import json

json_file = "Data/graph_2.jsn"
vertices = set()
with open(json_file,"r") as data:
    test = json.load(data)
    for edge in test:
        vertices.add(edge[0])
        vertices.add(edge[1])
        print(edge[0],edge[1])
print(vertices)
