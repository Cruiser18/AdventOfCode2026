solutionDictionary = { }

with open("program.txt", "r") as file:
    program = list(file.read())

print(program)

def createString(length):
    output = ""
    while len(output) < length :
        output = output + "roygbv"
    return output

#input: roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
def getBaseString(current, index):
    return current[index:] + "roygbvroygbv"

remainingWaypoints = getBaseString("roygbvroygbv",0)
indexList = [ ]

for n in program:
    #find first index of n in testwaypoints
    print(remainingWaypoints)
    print("Waypoint: ", n)
    index = remainingWaypoints.find(n,1)
    print("Index: ", index)
    remainingWaypoints = getBaseString(remainingWaypoints,index)
    #saveIndex to list for later use
    indexList.append(index)

print(sum(indexList))
# Should be 1, 3, 6, 1, 5