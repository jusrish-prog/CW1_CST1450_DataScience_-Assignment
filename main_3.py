#Task 6 - Using Graphs from Json files to find mst
from main import Graph
import json

json_file = "Data/graph_2.jsn"

with open(json_file,"r") as data:
    test = json.load(data)