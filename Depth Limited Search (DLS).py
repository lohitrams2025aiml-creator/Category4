def depth_limited_search(graph, node, goal, limit):
    print("Visiting:", node, "Depth:", limit)
    if node == goal:
        return True
    if limit == 0:
        return False
    for neighbor in graph[node]:
        if depth_limited_search(
            graph,
            neighbor,
            goal,
            limit - 1
        ):
            return True
    return False
graph = {
    "Room1": ["Room2", "Room3"],
    "Room2": ["Room4"],
    "Room3": ["Room5"],
    "Room4": ["Room6"],
    "Room5": ["Room7"],
    "Room6": [],
    "Room7": []
}
start = "Room1"
goal = "Room6"
limit = 2
found = depth_limited_search(
    graph,
    start,
    goal,
    limit
)
print("\nGoal Found:", found)
