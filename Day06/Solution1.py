with open("input.txt", "r") as file:
    data = file.read()

connections = data.splitlines()


def ParseInput(connections):
    connectionDict = {}
    for connection in connections:
        node, neighbors = connection.split("-")
        for neighbor in neighbors.split(","):
            if node not in connectionDict:
                connectionDict[node] = []
            if neighbor not in connectionDict:
                connectionDict[neighbor] = []
            connectionDict[node].append(neighbor)
            connectionDict[neighbor].append(node)
    return connectionDict

parsedConnections = ParseInput(connections)

edges = []

for connection in parsedConnections.items():
    if len(connection[1]) <= 3:
        edges.append(connection[0])

seen = set()
queue = list(edges)

last = -1

while len(queue) > 0:

    current = queue.pop(0)

    if current not in seen:
        seen.add(current)
        last = current
        for neighbor in parsedConnections[current]:
            if neighbor not in seen:
                queue.append(neighbor)


#print("ParsedConnections:", parsedConnections)
#print("Edges:", edges)
#print("Seen:", seen)
#print("Queue:", queue)
print(f"Last node visited: {last}")