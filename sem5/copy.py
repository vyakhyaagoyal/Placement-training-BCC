class Graph:
    def __init__(self):
        self.adjancy_List = {}  #{} =>means dictionary  

    def add_vertex(self, vertex):
        if vertex not in self.adjancy_List.keys():
            self.adjancy_List[vertex] =[] #[]=>value as empty list
            return True 
        return False 

    def print_graph(self):
        for vertex in self.adjancy_List.keys():
            print(vertex, ":", self.adjancy_List[vertex])         #[vertex]=> value as a key milegi 
    def add_edge(self, vertex1, vertex2):
        if vertex1 in self.adjancy_List and vertex2 in self.adjancy_List.keys(): #logical and 
            self.adjancy_List[vertex1].append(vertex2)
            return True
        return False 
    
    def remove_vertex(self, vertex):
        if vertex in self.adjancy_List.keys():
            for other_vertex in self.adjancy_List[vertex]:
                self.adjancy_List[other_vertex].remove(vertex)
            del     self.adjancy_List[vertex]
            return True
        return False    
    
    def remove_edge(self, vertex1, vertex2):
        pass


graph = Graph()
graph.add_vertex('A')   
graph.add_vertex('B') 
graph.add_vertex('C') 
graph.add_vertex('D') 
graph.add_vertex('E') 
graph.add_vertex('F') 

graph.add_edge('A','B')
graph.add_edge('A','C')

graph.add_edge('B','A')
graph.add_edge('B','D')
graph.add_edge('B','E')

graph.add_edge('C','A')
graph.add_edge('C','E')

graph.add_edge('D','B')
graph.add_edge('D','F')
graph.add_edge('D','E')

graph.add_edge('E','C')
graph.add_edge('E','D')
graph.add_edge('E','F')

graph.add_edge('F','D')
graph.add_edge('F','E')

graph.print_graph()