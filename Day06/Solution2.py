from math import sqrt
from itertools import product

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

def constructGrid(graph):
    dim = int(sqrt(len(graph)))
    #print(f"Constructing a {dim}x{dim} grid from graph with {len(graph)} nodes.")
    grid = [[0] * dim for _ in range(dim)]
    corners = [key for key, value in graph.items() if len(value) <= 2]

    nbrs = graph[corners[0]]
    #print(corners)
    grid[0][0] = corners[0]
    grid[0][1] = nbrs[0]
    grid[1][0] = nbrs[1]
    #print(f"Grid after placing corners and neighbors: {grid}")

    for i in range(2, dim):
        nbr = [x for x in graph[grid[0][i-1]]
            if len(graph[x]) <= 3 and x != grid[0][i-2]]
        grid[0][i] = nbr[0]

    for i in range(2, dim):
        nbr = [x for x in graph[grid[i-1][0]]
            if len(graph[x]) <= 3 and x != grid[i-2][0]]
        grid[i][0] = nbr[0]

    for i in range(1, dim):
        for j in range(1, dim):
            top = graph[grid[i-1][j]]
            left_set = set(graph[grid[i][j-1]])
            common = [x for x in top if x in left_set and x != grid[i-1][j-1]]
            grid[i][j] = common[0] if common else 0
    return grid

def findCoord(grid, node):
    for r, row in enumerate(grid):
        for c, value in enumerate(row):
            if value == node:
                return (r, c)
    print(f"Node {node} not found in grid.")
    return None

def orient(r, c, swap_axes, flip_r, flip_c):
    rr = -r if flip_r else r
    cc = -c if flip_c else c
    return (cc, rr) if swap_axes else (rr, cc)

graph = ParseInput(connections)
grid = constructGrid(graph)

#print(isinstance(grid[0][0], str))

r1, c1 = findCoord(grid, "1")
r2, c2 = findCoord(grid, "2")
r3, c3 = findCoord(grid, "3")
rTarget, cTarget = findCoord(grid, "2026")

x1 = 47
y1 = 30
x2 = 29
y2 = 59
x3 = 56
y3 = 35

for swap_axes, flip_r, flip_c in product([False, True], repeat=3):
    u1, v1 = orient(r1, c1, swap_axes, flip_r, flip_c)
    u2, v2 = orient(r2, c2, swap_axes, flip_r, flip_c)
    u3, v3 = orient(r3, c3, swap_axes, flip_r, flip_c)

    match2 = (u2 - u1) == x2 - x1 and (v2 - v1) == y2 - y1
    match3 = (u3 - u1) == x3 - x1 and (v3 - v1) == y3 - y1

    if match2 and match3:
        u_t, v_t = orient(rTarget, cTarget, swap_axes, flip_r, flip_c)
        final_x = x1 + (u_t - u1)
        final_y = y1 + (v_t - v1)
        print(f"{final_x},{final_y}")
    else:
        print("No matching orientation found for this combination.")

#print("Constructed Grid:", grid)