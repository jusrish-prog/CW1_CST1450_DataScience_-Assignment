#CST 1450 Data Science Assignment - Minimum Weight Spanning tree

#Task 1
class Edge:
    def __init__(self,vertex_1,vertex_2,weight):

        if not isinstance(weight,(int,float)):
            raise TypeError("Weight should be a number!(not a string)")

        if weight <= 0:
            raise ValueError("Weight should be greater than zero(0)!")

        self.vertex_1 = vertex_1
        self.vertex_2 = vertex_2
        self.weight = weight

class Graph:
    def __init__(self):
        self.edges = []

    def add_edge(self,edge):
        if edge.vertex_1 == edge.vertex_2:
            raise ValueError("Edge should not start and end with same vertex!")

        else:
            self.edges.append(edge)

    def list_vertices(self):
        vertices = set()

        for edge in self.edges:
            vertices.add(edge.vertex_1)
            vertices.add(edge.vertex_2)

        return vertices

    def adjacent_vertices(self,vertex1,vertex2):

        for edge in self.edges:
            if vertex1 == edge.vertex_1 and vertex2 == edge.vertex_2:
                return True

            if vertex2 == edge.vertex_1 and vertex1 == edge.vertex_2:
                            return True
            
        return False

    def neighbours(self,vertex):
        neighbours = []

        for edge in self.edges:
            if vertex == edge.vertex_1:
                neighbours.append(edge.vertex_2)

            if vertex == edge.vertex_2:
                neighbours.append(edge.vertex_1)

        return neighbours
    

#Task 4 - Checking if graph is connected using Depth First Search

    def check_connection(self):

        stack = []
        visited = []

        vertices = self.list_vertices()
        vertices_list = list(vertices)

        initial_node = vertices_list[0]
        stack.append(initial_node)

        while len(stack) != 0:
            current_node = stack.pop()

            if current_node not in visited:
                visited.append(current_node)

                for neighbour in self.neighbours(current_node):

                    if neighbour in visited:
                        continue

                    else:
                        stack.append(neighbour)

        if len(visited) == len(vertices):
            return True
        else:
            return False
                
                    

#Task 5 - Union find implementation and Kruskal Algorithm

    def union_find(self):

        vertices = self.list_vertices()
        self.parent = {}

        for vertex in vertices:
            self.parent[vertex] = vertex

        return self.parent

    def find(self,vertex):
        while self.parent[vertex] != vertex:
            vertex = self.parent[vertex]

        return vertex

    def union(self,vertex_1,vertex_2):
        root_1 = self.find(vertex_1)
        root_2 = self.find(vertex_2)

        if root_1 != root_2:
            self.parent[root_1] = root_2

    def mst(self):
        vertices = self.list_vertices()
        mst_edges = []
        total_weight = 0

        if self.check_connection() == False:
            raise Exception("Graph is not connected!")
        
        else:
            self.union_find()
            self.edges.sort(key= lambda edge: edge.weight)

            for edge in self.edges:
                if self.find(edge.vertex_1) == self.find(edge.vertex_2):
                    continue
                else:

                    mst_edges.append(edge)
                    self.union(edge.vertex_1, edge.vertex_2)
                    total_weight += edge.weight

                    if len(mst_edges) == len(vertices) - 1:
                        break
                    
            return mst_edges, total_weight
 
#Task 6 - Finding MST from graph in Json files













#Checking and Testing of Edge/Graph

edge_1 = Edge("A","B",3)
edge_2 = Edge("C","B",2)
graph = Graph()

graph.add_edge(edge_1)
graph.add_edge(edge_2)

# for edge in graph.edges:
#     print(edge.vertex_1, edge.vertex_2, edge.weight) 

# print(graph.list_vertices())
# print(graph.adjacent_vertices("B","A"))
# print(graph.neighbours("B"))

# print(graph.check_connection())

# print(graph.union_find())
# graph.union("A","C")
# print(graph.parent)
# print(graph.find("A"))
mst_edges, total_weight = graph.mst()
for edge in mst_edges:
    print(edge.vertex_1, edge.vertex_2, edge.weight)

print(f"Total Weight of Mst: {total_weight}")