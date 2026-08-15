from collections import deque
def bfs(graph, start, goal):
    queue = deque([[start]])
    visited = set()
    while queue:
        path = queue.popleft()
        node = path[-1]
        if node == goal:
            return path
        if node not in visited:
            visited.add(node)
            for neighbor in graph[node]:
                new_path = path + [neighbor]
                queue.append(new_path)
    return None
graph = {
    "Chennai": ["Bangalore", "Hyderabad"],
    "Bangalore": ["Chennai", "Mumbai"],
    "Hyderabad": ["Chennai", "Delhi"],
    "Mumbai": ["Bangalore", "Delhi"],
    "Delhi": ["Hyderabad", "Mumbai"]
}
start = "Chennai"
goal = "Delhi"
path = bfs(graph, start, goal)
print("BFS Shortest Path:")
print(" -> ".join(path))
