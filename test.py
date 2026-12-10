with open("testInput.txt", "r") as file:
    data = file.read()

# Make data into a 2-dimensional array of characters
grid = [list(line) for line in data.splitlines()]

def PrintTimeCalculator(grid):
    # Go over each row and column while rembering the index of the row and column.
    totalPrintTime = 0
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            match grid[row][col]:
                case "F":
                    totalPrintTime += 5 * (1 + (row) + ((col) * 1000))
                case "L":
                    totalPrintTime += 11 * (1 + (row) + ((col) * 1000))
                case "7":
                    totalPrintTime += 7 * (1 + (row) + ((col) * 1000))
                case "J":
                    totalPrintTime += 13 * (1 + (row) + ((col) * 1000))
                case "|":
                    totalPrintTime += 2 * (1 + (row) + ((col) * 1000))
                case "-":
                    totalPrintTime += 3 * (1 + (row) + ((col) * 1000))
                case _:
                    totalPrintTime += 0
    return totalPrintTime

def checkRight(grid, row, col):
    if col + 1 < len(grid[row]):
        match grid[row][col + 1]:
            case ".":
                return True
            case "-":
                return True
            case "7":
                return True
            case "J":
                return True
            case _ :
                return False
    return False

def checkLeft(grid, row, col):
    if col - 1 >= 0:
        match grid[row][col - 1]:
            case ".":
                return True
            case "-":
                return True
            case "F":
                return True
            case "L":
                return True
            case _ :
                return False
    else:
        return False

def checkUp(grid, row, col):
    if row - 1 >= 0:
        match grid[row - 1][col]:
            case ".":
                return True
            case "|":
                return True
            case "F":
                return True
            case "7":
                return True
            case _ :
                return False
    else:
        return False

def checkDown(grid, row, col):
    if row + 1 < len(grid):
        match grid[row + 1][col]:
            case ".":
                return True
            case "|":
                return True
            case "L":
                return True
            case "J":
                return True
            case _ :
                return False
    else:
        return False

def RepairGrid(grid):
    # Go over each row and column while rembering the index of the row and column.
    # Fix corners first
    if grid[0][0] == ".":
        grid[0][0] = "F"
    if grid[0][-1] == ".":
        grid[0][-1] = "7"
    if grid[-1][0] == ".":
        grid[-1][0] = "L"
    if grid[-1][-1] == ".":
        grid[-1][-1] = "J"

    # Go over each row and column while rembering the index of the row and column.
    gridChanged = True

    while gridChanged:
        gridChanged = False
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == "#":
                    gridAndChanged = checkValidConnectionAndUpdateGrid(grid, row, col)
                    grid = gridAndChanged[0]
                    gridChanged = gridAndChanged[1]

                if grid[row][col] == ".":
                    print(f"Checking cell at ({row}, {col}) for possible connections.")
                    #print(f"Cell to the left: {grid[row][col-1] if col - 1 >= 0 else 'N/A'}")
                    if col - 1 >= 0 and col + 1 < len(grid[row]):
                        canLeftAndRight = checkValidConnectionLeftAndRight([grid[row][col-1], grid[row][col+1]])
                        print(f"Can connect left and right: {canLeftAndRight}")
                        if canLeftAndRight:
                            grid[row][col] = "-"
                            gridChanged = True
                    if row - 1 >= 0 and row + 1 < len(grid):
                        canUpAndDown = checkValidConnectionUpAndDown([grid[row-1][col], grid[row+1][col]])
                        print(f"Can connect up and down: {canUpAndDown}")
                        if canUpAndDown:
                            grid[row][col] = "|"
                            gridChanged = True
                    gridAndChanged = checkValidConnectionAndUpdateGrid(grid, row, col)
                    grid = gridAndChanged[0]
                    gridChanged = gridAndChanged[1]
        print("\n")
        for row in grid:
            print("".join(row))

    return grid

def checkValidConnectionAndUpdateGrid(grid, row, col):
    #check cell to the left. If exists, check for connections
    if col - 1 >= 0:
        match grid[row][col - 1]:
            case ".":
                #canConnectRight = checkRight(grid, row, col)
                canConnectLeft = checkLeft(grid, row, col)
                canConnectUp = checkUp(grid, row, col)
                canConnectDown = checkDown(grid, row, col)
                numberOfPossibleConnections = sum([canConnectLeft, canConnectUp, canConnectDown])
                if numberOfPossibleConnections == 2:
                    if canConnectLeft and canConnectUp:
                        grid[row][col - 1] = "J"
                        return (grid, True)
                    elif canConnectLeft and canConnectDown:
                        grid[row][col - 1] = "7"
                        return (grid, True)
                    elif canConnectUp and canConnectDown:
                        grid[row][col - 1] = "|"
                        return (grid, True)
                    elif canConnectLeft:
                        grid[row][col - 1] = "-"
                        return (grid, True)
                return (grid, False)
            case _:
                return (grid, False)
    # check cell to the right. If exists, check for connections
    if col + 1 < len(grid[row]):
        match grid[row][col + 1]:
            case ".":
                canConnectRight = checkRight(grid, row, col)
                #canConnectLeft = checkLeft(grid, row, col)
                canConnectUp = checkUp(grid, row, col)
                canConnectDown = checkDown(grid, row, col)
                numberOfPossibleConnections = sum([canConnectRight, canConnectUp, canConnectDown])
                if numberOfPossibleConnections == 2:
                    if canConnectRight and canConnectUp:
                        grid[row][col + 1] = "L"
                        return (grid, True)
                    elif canConnectRight and canConnectDown:
                        grid[row][col + 1] = "F"
                        return (grid, True)
                    elif canConnectUp and canConnectDown:
                        grid[row][col + 1] = "|"
                        return (grid, True)
                    elif canConnectRight:
                        grid[row][col + 1] = "-"
                        return (grid, True)
                return (grid, False)
            case _:
                return (grid, False)
    #check cell above. If exists, check for connections
    if row - 1 >= 0:
        match grid[row - 1][col]:
            case ".":
                canConnectRight = checkRight(grid, row, col)
                canConnectLeft = checkLeft(grid, row, col)
                canConnectUp = checkUp(grid, row, col)
                #canConnectDown = checkDown(grid, row, col)
                numberOfPossibleConnections = sum([canConnectRight, canConnectLeft, canConnectUp])
                if numberOfPossibleConnections == 2:
                    if canConnectLeft and canConnectUp:
                        grid[row - 1][col] = "J"
                        return (grid, True)
                    elif canConnectRight and canConnectUp:
                        grid[row - 1][col] = "L"
                        return (grid, True)
                    elif canConnectLeft and canConnectRight:
                        grid[row - 1][col] = "-"
                        return (grid, True)
                    elif canConnectUp:
                        grid[row - 1][col] = "|"
                        return (grid, True)
                return (grid, False)
            case _:
                return (grid, False)
    #check cell below. If exists, check for connections
    if row + 1 < len(grid):
        match grid[row + 1][col]:
            case ".":
                canConnectRight = checkRight(grid, row, col)
                canConnectLeft = checkLeft(grid, row, col)
                #canConnectUp = checkUp(grid, row, col)
                canConnectDown = checkDown(grid, row, col)
                numberOfPossibleConnections = sum([canConnectRight, canConnectLeft, canConnectDown])
                if numberOfPossibleConnections == 2:
                    if canConnectLeft and canConnectDown:
                        grid[row + 1][col] = "7"
                        return (grid, True)
                    elif canConnectRight and canConnectDown:
                        grid[row + 1][col] = "F"
                        return (grid, True)
                    elif canConnectLeft and canConnectRight:
                        grid[row + 1][col] = "-"
                        return (grid, True)
                    elif canConnectDown:
                        grid[row + 1][col] = "|"
                        return (grid, True)
                return (grid, False)
            case _:
                return (grid, False)

def checkValidConnectionLeftAndRight(cols):
    #check if the left and right columns are valid connectors
    if cols[0] in ["F", "L", "-"] and cols[1] in ["7", "J", "-"]:
        return True
    return False
def checkValidConnectionUpAndDown(rows):
    #check if the up and down columns are valid connectors
    if rows[0] in ["F", "7", "|"] and rows[1] in ["L", "J", "|"]:
        return True
    return False

repairedGrid = RepairGrid(grid)
print(PrintTimeCalculator(repairedGrid))
# Print with splitlines
for row in repairedGrid:
    print("".join(row))


