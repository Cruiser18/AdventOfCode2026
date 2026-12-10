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
                    #check cell to the left. If exists, check for connections
                    if col - 1 >= 0:
                        match grid[row][col - 1]:
                            case ".":
                                #canConnectRight = checkRight(grid, row, col)
                                canConnectLeft = checkLeft(grid, row, col)
                                canConnectUp = checkUp(grid, row, col)
                                canConnectDown = checkDown(grid, row, col)
                                numberOfPossibleConnections = sum([canConnectRight, canConnectLeft, canConnectUp, canConnectDown])
                                if numberOfPossibleConnections == 2:
                                    if canConnectLeft and canConnectUp:
                                        grid[row][col - 1] = "J"
                                    elif canConnectLeft and canConnectDown:
                                        grid[row][col - 1] = "7"
                                    elif canConnectUp and canConnectDown:
                                        grid[row][col - 1] = "|"
                                    elif canConnectLeft:
                                        grid[row][col - 1] = "-"
                            case _:
                                pass
                    # check cell to the right. If exists, check for connections
                    if col + 1 < len(grid[row]):
                        match grid[row][col + 1]:
                            case ".":
                                canConnectRight = checkRight(grid, row, col)
                                #canConnectLeft = checkLeft(grid, row, col)
                                canConnectUp = checkUp(grid, row, col)
                                canConnectDown = checkDown(grid, row, col)
                                numberOfPossibleConnections = sum([canConnectRight, canConnectLeft, canConnectUp, canConnectDown])
                                if numberOfPossibleConnections == 2:
                                    if canConnectRight and canConnectUp:
                                        grid[row][col + 1] = "L"
                                    elif canConnectRight and canConnectDown:
                                        grid[row][col + 1] = "F"
                                    elif canConnectUp and canConnectDown:
                                        grid[row][col + 1] = "|"
                                    elif canConnectRight:
                                        grid[row][col + 1] = "-"
                            case _:
                                pass
                    #check cell above. If exists, check for connections
                    if row - 1 >= 0:
                        match grid[row - 1][col]:
                            case ".":
                                canConnectRight = checkRight(grid, row, col)
                                canConnectLeft = checkLeft(grid, row, col)
                                canConnectUp = checkUp(grid, row, col)
                                #canConnectDown = checkDown(grid, row, col)
                                numberOfPossibleConnections = sum([canConnectRight, canConnectLeft, canConnectUp, canConnectDown])
                                if numberOfPossibleConnections == 2:
                                    if canConnectLeft and canConnectUp:
                                        grid[row - 1][col] = "J"
                                    elif canConnectRight and canConnectUp:
                                        grid[row - 1][col] = "L"
                                    elif canConnectLeft and canConnectRight:
                                        grid[row - 1][col] = "-"
                                    elif canConnectUp:
                                        grid[row - 1][col] = "|"
                            case _:
                                pass
                    #check cell below. If exists, check for connections
                    if row + 1 < len(grid):
                        match grid[row + 1][col]:
                            case ".":
                                canConnectRight = checkRight(grid, row, col)
                                canConnectLeft = checkLeft(grid, row, col)
                                #canConnectUp = checkUp(grid, row, col)
                                canConnectDown = checkDown(grid, row, col)
                                numberOfPossibleConnections = sum([canConnectRight, canConnectLeft, canConnectUp, canConnectDown])
                                if numberOfPossibleConnections == 2:
                                    if canConnectLeft and canConnectDown:
                                        grid[row + 1][col] = "7"
                                    elif canConnectRight and canConnectDown:
                                        grid[row + 1][col] = "F"
                                    elif canConnectLeft and canConnectRight:
                                        grid[row + 1][col] = "-"
                                    elif canConnectDown:
                                        grid[row + 1][col] = "|"
                            case _:
                                pass

                if grid[row][col] == ".":
                    # We know we will have to replace this with one of the connectors
                    canConnectRight = checkRight(grid, row, col)
                    canConnectLeft = checkLeft(grid, row, col)
                    canConnectUp = checkUp(grid, row, col)
                    canConnectDown = checkDown(grid, row, col)
                    print(f"Row: {row}, Col: {col}, canConnectRight: {canConnectRight}, canConnectLeft: {canConnectLeft}, canConnectUp: {canConnectUp}, canConnectDown: {canConnectDown}")
                    numberOfPossibleConnections = sum([canConnectRight, canConnectLeft, canConnectUp, canConnectDown])
                    if numberOfPossibleConnections == 2:
                        if canConnectRight and canConnectLeft:
                            grid[row][col] = "-"
                            gridChanged = True
                        elif canConnectRight and canConnectDown:
                            grid[row][col] = "F"
                            gridChanged = True
                        elif canConnectUp and canConnectLeft:
                            grid[row][col] = "J"
                            gridChanged = True
                        elif canConnectDown and canConnectLeft:
                            grid[row][col] = "7"
                            gridChanged = True
                        elif canConnectUp and canConnectRight:
                            grid[row][col] = "L"
                            gridChanged = True
                        elif canConnectUp and canConnectDown:
                            grid[row][col] = "|"
                            gridChanged = True
                    gridChanged = True
        print("\n")
        for row in grid:
            print("".join(row))

    return grid

print (PrintTimeCalculator(grid))

# Print with splitlines
repairedGrid = RepairGrid(grid)
for row in repairedGrid:
    print("".join(row))