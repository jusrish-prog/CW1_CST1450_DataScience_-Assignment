#CST 1450 Data Science Assignment - Minimum Weight Spanning tree
#Please Note that main.py contains Task1,Task 4 and Task 5.

#Task 1 - Creating Edge and Graph classes.

class Edge:                                       #Creating edge class.
    def __init__(self,vertex_1,vertex_2,weight):  #Constructor method to construct an object(init = initialize, self is given and the rest are attributes).

        if not isinstance(weight,(int,float)):                          #Checking if weight is a number and raising error when incorrect.
            raise TypeError("Weight should be a number!(not a string)") 

        if weight <= 0:                                                 #Checking if weight is greater than zero and raising error when incorrect.
            raise ValueError("Weight should be greater than zero(0)!")

        self.vertex_1 = vertex_1  #Defining the object attributes one by one.
        self.vertex_2 = vertex_2
        self.weight = weight

class Graph:               #Creating Graph class.
    def __init__(self):    #Constructor method to construct object.(init == initialize).No object attributes are given.
        self.edges = []    #Defining self.edges list(graph.edges).

    def add_edge(self,edge):                 #defining method for graph class.Edge is passed as argument.
        if edge.vertex_1 == edge.vertex_2:   #Checking if an edge starts and ends with the same vertex. If true, an exception is raised.
            raise ValueError("Edge should not start and end with same vertex!")

        else:
            self.edges.append(edge)         #If edge does not start and end with same vertex, it is appended to self.edges(graph.edges).

    def list_vertices(self):                #Defining method for graph class.No argument is passed as method will only vertices in self.edges.
        vertices = set()                    #Vertices set is defined.

        for edge in self.edges:             #Looping through each edge in self.edges.
            vertices.add(edge.vertex_1)     #Vertex 1 and vertex 2 are added to vertices.set().
            vertices.add(edge.vertex_2)

        return vertices                     #Vertices set is returned to function call.

    def adjacent_vertices(self,vertex1,vertex2):    #defining method for graph class to check if two vertices are adjacent.(2 vertices are passed as argument).

        for edge in self.edges:                                        #Looping through each edge in self.edges.
            if vertex1 == edge.vertex_1 and vertex2 == edge.vertex_2:  #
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


    def check_connection(self):

        self.union_find()
        count = set()

        for edge in self.edges:
            self.union(edge.vertex_1,edge.vertex_2)

        for vertex in self.parent:
            root = self.find(vertex)
            count.add(root)

        if len(count) == 1:
            return True
        else:
            return False
           

#Task 5 - Union find implementation and Kruskal Algorithm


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
                    self.union(edge.vertex_1,edge.vertex_2)
                    total_weight += edge.weight

                    if len(mst_edges) == len(vertices) - 1:
                        break

            return mst_edges, total_weight
            


#Checking and Testing of Edge/Graph
if __name__ == "__main__":

    edge_1 = Edge("A","B",3)
    edge_2 = Edge("D","B",2)
    edge_3 = Edge("A","D",5)
    graph = Graph()

    graph.add_edge(edge_1)
    graph.add_edge(edge_2)
    graph.add_edge(edge_3)

    for edge in graph.edges:
        print(edge.vertex_1, edge.vertex_2, edge.weight) 

    print(f"Vertices in graph : {graph.list_vertices()}")
    print(f"Adjacency : {graph.adjacent_vertices("B","D")}")
    print(f"Neighbours of given vertex : {graph.neighbours("A")}")



    graph.union_find()
    graph.union("A","D")

    print(f"Initial dictionary : {graph.parent}")
    print(f"Root of given vertex : {graph.find("A")}")
    
    print(f"Connected : {graph.check_connection()}")
    print(f"Updated Dictionary : {graph.parent}")

    mst_edges, total_weight = graph.mst()
    for edge in mst_edges:
        print(edge.vertex_1, edge.vertex_2, edge.weight)

    print(f"Total Weight of Mst = {total_weight}")
