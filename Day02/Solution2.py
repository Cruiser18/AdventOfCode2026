solutionDictionary = { }

# Read file testData
with open("data.txt", "r") as file:
    testData = file.read()

for n in testData.splitlines():
    if n in solutionDictionary:
        solutionDictionary[n] += 1
    else:
        solutionDictionary[n] = 1

solutionDictionary = dict(sorted(solutionDictionary.items(), key=lambda item: item[1], reverse=True))

#take bottom 3 values of solutionDictionary
solutionDictionary = dict(list(solutionDictionary.items())[-3:])

solution = int(list(solutionDictionary.keys())[0]) * int(list(solutionDictionary.keys())[1]) * int(list(solutionDictionary.keys())[2])

print(solution)