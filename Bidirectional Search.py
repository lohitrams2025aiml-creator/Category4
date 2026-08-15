from collections import deque
def bidirectional_search(graph, start, goal):
    if start == goal:
        return [start]
    front_queue = deque([[start]])
    back_queue = deque([[goal]])
    front_visited = {start: [start]}
    back_visited = {goal: [goal]}
    while front_queue and back_queue:
        front_path = front_queue.popleft()
        front_node = front_path[-1]
        for neighbor in graph[front_node]:
            if neighbor not in front_visited:
                new_path = front_path + [neighbor]
                front_visited[neighbor] = new_path
                front_queue.append(new_path)
                if neighbor in back_visited:
                    path_from_goal = back_visited[neighbor]
                    return new_path + path_from_goal[-2::-1]
        back_path = back_queue.popleft()
        back_node = back_path[-1]
        for neighbor in graph[back_node]:
            if neighbor not in back_visited:
                new_path = back_path + [neighbor]
                back_visited[neighbor] = new_path
                back_queue.append(new_path)
                if neighbor in front_visited:
                    path_from_start = front_visited[neighbor]
                    return path_from_start + new_path[-2::-1]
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
path = bidirectional_search(graph, start, goal)
print("Bidirectional Search Path:")
print(" -> ".join(path))
