#CST 1450 Data Science Assignment - Minimum Weight Spanning tree
#Please Note that main.py contains Task1,Task 4 and Task 5.

#Task 1 - Creating Edge and Graph classes.

class Edge:                                       #Creating edge class.
    def __init__(self,vertex_1,vertex_2,weight):  #Constructor method to construct an object(init = initialize, self is given and the rest are attributes).

        if not isinstance(weight,(int,float)):                          #Checking if weight is a number and raising error when incorrect.
            raise TypeError("Weight should be a number!(not a string)") 

        if weight <= 0:                                                 #Checking if weight is greater than zero and raising error when incorrect.
            raise ValueError("Weight should be greater than zero(0)!")

        self.vertex_1 = vertex_1                                        #Defining the object attributes one by one.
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

    def adjacent_vertices(self,vertex1,vertex2):                       #Defining method for graph class to check if two vertices are adjacent.(2 vertices are passed as argument).

        for edge in self.edges:                                        #Looping through each edge in graph.edges.
            if vertex1 == edge.vertex_1 and vertex2 == edge.vertex_2:  #If vertex 1 and vertex 2 entered are in the same edge in graph.edges, returned value is True.
                return True

            if vertex2 == edge.vertex_1 and vertex1 == edge.vertex_2:  #If vertex 1 and vertex 2 entered are in the same edge but in different order in graph.edges, returned value is still True.
                return True                                            #Adjacency checks if 2 vertices are in same edge, so order does matter for it to be True.
            
        return False                                                   #If vertices are not adjacent(in same edge), returned value is False.

    def neighbours(self,vertex):                                       #Defining method neighbours for graph class.It takes a vertex as an argument and returns its neighbours.
        neighbours = []                                                #Neighbours list is created.

        for edge in self.edges:                                        #Looping through each edge in graph.edges.
            if vertex == edge.vertex_1:                                #If vertex passed as argument is first vertex in edge, second vertex in same edge added to list.
                neighbours.append(edge.vertex_2)

            if vertex == edge.vertex_2:                                #If vertex passed as argument is second vertex in edge, first vertex in same edge added to list.
                neighbours.append(edge.vertex_1)

        return neighbours                                              #return neighbours list to function call.
    

#Task 4 - Checking if graph is connected using Union-Find method.

                
    def union_find(self):                       #Defining union find method.

        vertices = self.list_vertices()         #Method above list_vertices() is passed to vertices variable here.It stores the vertices from the vertices set defined in graph class above.
        self.parent = {}                        #Parent dictionary defined here.(Empty)

        for vertex in vertices:                 #Looping through each vertex in vertices.
            self.parent[vertex] = vertex        #Each vertex now becomes its own parent.{"A":"A","B":"B"}(Key - value pairs)

        return self.parent                      #Return modified dictionary to function call.

    def find(self,vertex):                      #Defining find method.It takes a vertex as an argument and it finds the parent of that given vertex.

        while self.parent[vertex] != vertex:    #while given vertex is not its own parent,given vertex's parent now becomes itself.
            vertex = self.parent[vertex]        
        
        return vertex                           #Given vertex is returned to function call.

    def union(self,vertex_1,vertex_2):          #Defining union-find method.2 vertices are passed as arguments.
        root_1 = self.find(vertex_1)            #Parent of vertex1 is found using self.find(graph.find) and assigned to variable root_1.
        root_2 = self.find(vertex_2)            #Parent of vertex2 is found using self.find(graph.find) and assigned to variable root_2.

        if root_1 != root_2:                    #If root_1 is not equal to root_2(parent_1 != parent_2), root_2 becomes root_1's new parent.
            self.parent[root_1] = root_2


    def check_connection(self):                       #Defining method to check_connection.

        self.union_find()                             #We call union find here to get parent dictionary.
        count = set()                                 #Creating a set to store count how many times a vertex is its own parent.

        for edge in self.edges:                       #Looping through each edge in self.edges(graph.edges).  
            self.union(edge.vertex_1,edge.vertex_2)   #Calling self.union here finds root of vertices of edge and change the root of vertex_1 to root of vertex_2.
#Exp:Union("A","B") changes dictionary from {"A":"A","B":"B"} to {"A":"B","B":"B"}.This repeats for other vertices as well until last one.


        for vertex in self.parent:                    #Looping through each vertex in parent dictionary.
#Due to union above, parent dictionary changes; at some point, the vertices will have a common root.
#Eg dict will look like this{"A":"B","B":"C","C":"C"}.So,find() will find only a common root for all vertices.
            root = self.find(vertex)                  
            count.add(root)                           #Common root added to count set.

        if len(count) == 1:                           #If length of count set is 1, returned value is True.
            return True
        else:
            return False                              #If length of count set not 1(less or greater), returned value is False.
           

#Task 5 - Kruskal Algorithm


    def mst(self):                                                       #Defining method to find minimum weight spanning tree.

        vertices = self.list_vertices()                                  #Once again, method above list_vertices() is passed to vertices variable here.It stores the vertices from the vertices set defined in graph class.
        mst_edges = []                                                   #List to store chosen edges to build mst.
        total_weight = 0                                                 #Initial weight of tree defined here.

        if self.check_connection() == False:                             #Connection check.If graph is not connected,an exception is raised.
            raise Exception("Graph is not connected!")

        else:
            self.union_find()                                             #If graph is connected, we call union find to get parent dictionary.
            
            self.edges.sort(key= lambda edge: edge.weight)                #Edges are sorted by weight using lambda function.

            for edge in self.edges:                                       #Looping through each edge in self.edges(graph.edges).
                if self.find(edge.vertex_1) == self.find(edge.vertex_2):  #If parent of vertex 1 in edge is equal to parent of vertex 2 in edge, it is skipped.
                    continue
                else:                                                     #Else, the edge is added to mst_edges list.
                    mst_edges.append(edge)
                    self.union(edge.vertex_1,edge.vertex_2)               #root_1 and root_2 do not have the same root, so root_2 becomes root_1's parent.
                    total_weight += edge.weight                           #The weight of each chosen edge is added to each other.

                    if len(mst_edges) == len(vertices) - 1:               #If length of vertices set is greater than length of mst_edges list by only one, stop the loop.
                        break

            return mst_edges, total_weight                                #The list and total_weight added are returned to function call.
            


#Checking and Testing of Edge/Graph

if __name__ == "__main__":   #if __name__ == "__main__". only runs the code on this py file.(main)

    edge_1 = Edge("A","B",3) #Creating edge object and assigning it to edge variable.
    edge_2 = Edge("D","B",2)
    edge_3 = Edge("A","D",5)
    graph = Graph()          #Creating Graph object.

    graph.add_edge(edge_1)   #Adding each edge variable to graph.edges using add_edge method.
    graph.add_edge(edge_2)
    graph.add_edge(edge_3)

    for edge in graph.edges:                                       #Looping through each edge in graph.edges, then printing each edge's vertices and weight.
        print(edge.vertex_1, edge.vertex_2, edge.weight) 

    print(f"Vertices in graph : {graph.list_vertices()}")          #Printing set of vertices in graph.
    print(f"Adjacency : {graph.adjacent_vertices("B","D")}")       #Printing output of method graph.adjacent_vertices().(TRUE or FALSE).
    print(f"Neighbours of given vertex : {graph.neighbours("A")}") #Printing output of method graph.neighbours().Prints list of neighbours of given vertex.



    graph.union_find()                                             #Calling union_find() to initialize parent dictionary.
    

    print(f"Initial dictionary : {graph.parent}")                  #Graph.union_find returns self.parent dictionary to function call.Prints initial dictionary.
    print(f"Root of given vertex : {graph.find("A")}")             #Prints the root of a vertex in dictionary.
    graph.union("A","D")                                           #Calling graph.union(vertex_1,vertex_2) will change root of A from A to D.
    
    print(f"Connected : {graph.check_connection()}")               #Printing result of running graph.check_connection().(TRUE or FALSE).
    print(f"Updated Dictionary : {graph.parent}")                  #Prints updated dictionary(Note: Dictionary is updated in check_connection() method. )

    mst_edges, total_weight = graph.mst()                          #remember method mst() returns mst_edges and total weight when graph.mst() is called, so i used the same variables to define it.
    for edge in mst_edges:                                         #Looping through each edge in mst_edges list and printing vertices and weight of edge.
        print(edge.vertex_1, edge.vertex_2, edge.weight)

    print(f"Total Weight of Mst = {total_weight}")                 #Printing Total weight of Mst.
