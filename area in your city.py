def dfs_matrix(graph, start, visited):
    print(start, end=" ")
    visited[start] = True
    for i in range(len(graph[start])):
        if graph[start][i] == 1 and not visited[i]:
            dfs_matrix(graph, i, visited)

from collections import deque
def bfs_list(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)

    while queue:
        vertex = queue.popleft()
        print(vertex, end=" ")
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                
adj_matrix = [

    [0,1,1,0,0],  
    [1,0,0,1,0],  
    [1,0,0,0,1],  
    [0,1,0,0,0],  
    [0,0,1,0,0]   
]

adj_list = {
    'A': ['B','C'],
    'B': ['A','D'],
    'C': ['A','E'],
    'D': ['B'],
    'E': ['C']
}

print("DFS Traversal (Adjacency Matrix) starting from A:")
visited = [False]*5
dfs_matrix(adj_matrix, 0, visited)  

print("\n\nBFS Traversal (Adjacency List) starting from A:")
bfs_list(adj_list, 'A')
