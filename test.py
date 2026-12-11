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

    def getCellsOnAllSides(grid, row, col):
        left = grid[row][col - 1] if col - 1 >= 0 else None
        right = grid[row][col + 1] if col + 1 < len(grid[row]) else None
        up = grid[row - 1][col] if row - 1 >= 0 else None
        down = grid[row + 1][col] if row + 1 < len(grid) else None
        print(f"Cell at ({row}, {col}) has neighbors: left={left}, right={right}, up={up}, down={down}")
        return left, right, up, down

    stopCounter = 0

    while gridChanged:
        gridChanged = False
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == "#":
                    # Checking left side for valid connectors
                    if col - 1 >= 0 and grid[row][col - 1] is not None:
                        upIsValidConnector = checkUp(grid, row - 1, col)
                        downIsValidConnector = checkDown(grid, row + 1, col)
                        leftIsValidConnector = checkLeft(grid, row, col - 1)
                        print(f"Cell at ({row}, {col}) has left neighbor {grid[row][col - 1]} with valid connections: up={upIsValidConnector}, down={downIsValidConnector}, left={leftIsValidConnector}")
                        if sum([upIsValidConnector, downIsValidConnector, leftIsValidConnector]) == 2:
                            if leftIsValidConnector and downIsValidConnector:
                                grid[row][col - 1] = "7"
                                gridChanged = True
                            elif leftIsValidConnector and upIsValidConnector:
                                grid[row][col - 1] = "J"
                                gridChanged = True
                            elif downIsValidConnector and upIsValidConnector:
                                grid[row][col - 1] = "|"
                                gridChanged = True
                    
                    if col + 1 < len(grid[row]) and grid[row][col + 1] is not None:
                        upIsValidConnector = checkUp(grid, row - 1, col)
                        downIsValidConnector = checkDown(grid, row + 1, col)
                        rightIsValidConnector = checkRight(grid, row, col + 1)
                        print(f"Cell at ({row}, {col}) has right neighbor {grid[row][col + 1]} with valid connections: up={upIsValidConnector}, down={downIsValidConnector}, right={rightIsValidConnector}")
                        if sum([upIsValidConnector, downIsValidConnector, rightIsValidConnector]) == 2:
                            if rightIsValidConnector and downIsValidConnector:
                                grid[row][col + 1] = "F"
                                gridChanged = True
                            elif rightIsValidConnector and upIsValidConnector:
                                grid[row][col + 1] = "L"
                                gridChanged = True
                            elif downIsValidConnector and upIsValidConnector:
                                grid[row][col + 1] = "|"
                                gridChanged = True
                    #Check cell above for valid connectors
                    if row - 1 >= 0 and grid[row - 1][col] is not None:
                        leftIsValidConnector = checkLeft(grid, row, col - 1)
                        rightIsValidConnector = checkRight(grid, row, col + 1)
                        upIsValidConnector = checkUp(grid, row - 1, col)
                        print(f"Cell at ({row}, {col}) has upper neighbor {grid[row - 1][col]} with valid connections: left={leftIsValidConnector}, right={rightIsValidConnector}, up={upIsValidConnector}")
                        if sum([leftIsValidConnector, rightIsValidConnector, upIsValidConnector]) == 2:
                            if leftIsValidConnector and upIsValidConnector:
                                grid[row - 1][col] = "J"
                                gridChanged = True
                            elif rightIsValidConnector and upIsValidConnector:
                                grid[row - 1][col] = "L"
                                gridChanged = True
                            elif leftIsValidConnector and rightIsValidConnector:
                                grid[row - 1][col] = "-"
                                gridChanged = True
                    #Check cell below for valid connectors
                    if row + 1 < len(grid) and grid[row + 1][col] is not None:
                        leftIsValidConnector = checkLeft(grid, row, col - 1)
                        rightIsValidConnector = checkRight(grid, row, col + 1)
                        downIsValidConnector = checkDown(grid, row + 1, col)
                        print(f"Cell at ({row}, {col}) has lower neighbor {grid[row + 1][col]} with valid connections: left={leftIsValidConnector}, right={rightIsValidConnector}, down={downIsValidConnector}")
                        if sum([leftIsValidConnector, rightIsValidConnector, downIsValidConnector]) == 2:
                            if leftIsValidConnector and downIsValidConnector:
                                grid[row + 1][col] = "7"
                                gridChanged = True
                            elif rightIsValidConnector and downIsValidConnector:
                                grid[row + 1][col] = "F"
                                gridChanged = True
                            elif leftIsValidConnector and rightIsValidConnector:
                                grid[row + 1][col] = "-"
                                gridChanged = True
                elif grid[row][col] == ".":
                    leftIsValidConnector = checkLeft(grid, row, col)
                    rightIsValidConnector = checkRight(grid, row, col)
                    downIsValidConnector = checkDown(grid, row, col)
                    upIsValidConnector = checkUp(grid, row, col)
                    print(f"Cell at ({row}, {col}) has valid connections: left={leftIsValidConnector}, right={rightIsValidConnector}, down={downIsValidConnector}, up={upIsValidConnector}")
                    # If there are only 2 connectors, then where one is just a . then a - or | can be placed
                    # If there are 3 or 4 connectors, but only two of them are not . then priority is on the not .
                    if sum([leftIsValidConnector, rightIsValidConnector, downIsValidConnector, upIsValidConnector]) == 2:
                        if leftIsValidConnector and rightIsValidConnector:
                            if grid[row][col-1] in ["F", "L", "-", "."] and grid[row][col+1] in ["J", "7", "-"] or grid[row][col-1] in ["F", "L", "-"] and grid[row][col+1] in ["J", "7", "-", "."]:
                                grid[row][col] = "-"
                                gridChanged = True
                        elif upIsValidConnector and downIsValidConnector:
                            print(f"Cell at ({row}, {col}) has valid vertical connections: up={upIsValidConnector}, down={downIsValidConnector}")
                            print(grid[row-1][col], grid[row+1][col])
                            if grid[row-1][col] in ["F", "7", "|", "."] and grid[row+1][col] in ["J", "L", "|"] or grid[row-1][col] in ["F", "7", "|"] and grid[row+1][col] in ["J", "L", "|", "."]:
                                grid[row][col] = "|"
                                gridChanged = True
                        if leftIsValidConnector and downIsValidConnector:
                            grid[row][col] = "7"
                            gridChanged = True
                        elif leftIsValidConnector and upIsValidConnector:
                            grid[row][col] = "J"
                            gridChanged = True
                        elif rightIsValidConnector and downIsValidConnector:
                            grid[row][col] = "F"
                            gridChanged = True
                        elif rightIsValidConnector and upIsValidConnector:
                            grid[row][col] = "L"
                            gridChanged = True
                    elif sum([leftIsValidConnector, rightIsValidConnector, downIsValidConnector, upIsValidConnector]) == 3:
                        if leftIsValidConnector and rightIsValidConnector and grid[row][col-1] in ["F", "L", "-"] and grid[row][col+1] in ["J", "7", "-"]:
                            grid[row][col] = "-"
                            gridChanged = True
                        elif upIsValidConnector and downIsValidConnector and grid[row-1][col] in ["F", "7", "|"] and grid[row+1][col] in ["J", "L", "|"]:
                            grid[row][col] = "|"
                            gridChanged = True
        print("\n")
        for row in grid:
            print("".join(row))
        if stopCounter == 10:
            break
        #stopCounter += 1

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

