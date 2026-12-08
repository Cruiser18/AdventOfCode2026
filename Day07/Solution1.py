with open("input.txt", "r") as file:
    data = file.read()

instructions = data.splitlines()

nodesWithAbsoluteCoordinates = {}
nodesBetween = {}
nodesWithRelativeCoordinates = {}
    

for instruction in instructions:
    if "is at" in instruction:
        node, coords = instruction.split(" is at ")
        x, y = map(int, coords.split(","))
        nodesWithAbsoluteCoordinates[node] = (x, y)
    elif "is between" in instruction:
        node, between = instruction.split(" is between ")
        node1, node2 = between.split(" and ")
        nodesBetween[node] = (node1, node2)
    elif "is" in instruction:
        node, offset = instruction.split(" is ")
        relative = offset.split(" from ")
        relativeFrom = relative[1]
        dx, dy = map(int, relative[0].split(","))
        nodesWithRelativeCoordinates[node] = (dx, dy, relativeFrom)

#print("Nodes with absolute coordinates:", nodesWithAbsoluteCoordinates)
#print("Nodes between other nodes:", nodesBetween)
#print("Nodes with relative coordinates:", nodesWithRelativeCoordinates)

confirmedNodesWithRelativeCoordinates = {}

for node, (dx, dy, relativeFrom) in nodesWithRelativeCoordinates.items():
    if relativeFrom in nodesWithAbsoluteCoordinates:
        confirmedNodesWithRelativeCoordinates[node] = (dx, dy, relativeFrom)
    elif relativeFrom in nodesBetween:
        node1, node2 = nodesBetween[relativeFrom]
        confirmedNodesWithRelativeCoordinates[node] = (dx, dy, relativeFrom)

# ...existing code...
allNodes = {**nodesWithAbsoluteCoordinates, **nodesWithRelativeCoordinates, **nodesBetween}
# ...existing code...

def getResult(current, nodes):
    match current:
        case (node, (x, y)) if isinstance(x, int):
            print(f"{node} is at {x},{y}")
            return (x, y)
        case (node, (dx, dy, relativeFrom)):
            print(f"{node} is at {dx},{dy} from {relativeFrom}")
            x, y = getResult((relativeFrom, nodes[relativeFrom]), nodes)
            return (x + dx, y + dy)
        case (node, (str() as node1, str() as node2)):
            print(f"{node} is between {node1} and {node2}")
            x1, y1 = getResult((node1, nodes[node1]), nodes)
            x2, y2 = getResult((node2, nodes[node2]), nodes)
            return (int((x1 + x2) / 2), int((y1 + y2) / 2))
        case _:
            raise ValueError(f"Unknown node format: {current}")

#print("All nodes:", allNodes)
# ...existing code...
shovelNode = ("SHOVEL", allNodes["SHOVEL"])
print(f"SHOVEL node: {shovelNode}")
result = getResult(shovelNode, allNodes)
# ...existing code...

print(f"Result for SHOVEL: {result}")