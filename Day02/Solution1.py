solutionDictionary = { }

# Read file testData
with open("testWaypoints.txt", "r") as file:
    testWaypoints = file.read()

with open("testProgram.txt", "r") as file:
    testProgram = list(file.read())

print(testWaypoints)
print(testProgram)

newIndex = 1
indexList = []

for n in testProgram:
    #find first index of n in testwaypoints
    index = testWaypoints.find(n, newIndex)
    #saveIndex to list for later use
    indexList.append(index)
    newIndex = index + 1

print(indexList)