def dfs(graph, current, goal, visited=None):
    if visited is None:
        visited = set()
    print("Visiting:", current)
    if current == goal:
        return True
    visited.add(current)
    for neighbor in graph[current]:

        if neighbor not in visited:
            if dfs(graph, neighbor, goal, visited):
                return True
    return False
graph = {
    "Main": ["Documents", "Pictures"],
    "Documents": ["Assignments", "Notes"],
    "Pictures": ["Photos", "Videos"],
    "Assignments": [],
    "Notes": ["AI"],
    "Photos": [],
    "Videos": [],
    "AI": []
}
start = "Main"
goal = "AI"
found = dfs(graph, start, goal)
print("\nGoal Found:", found)
