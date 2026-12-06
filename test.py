testDict = {}

testDict[(1, 2)] = True
testDict[(1, 3)] = False

print((1, 5) in testDict)

print(testDict[(1, 2)])
print(testDict[(1, 3)])