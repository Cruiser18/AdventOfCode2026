from math import floor

with open("testInput.txt", "r") as file:
    data = file.read()

instructions = data.split(" ")

def ApplyInstruction(input, currentScreenValue):
    #print(f"Applying instruction: {input} to currentScreenValue: {currentScreenValue}")
    match input:
        case _ if input.isdigit():
            return (currentScreenValue+input)
        case _ if "*" in input:
            temp = input.replace("*", "")
            if currentScreenValue == "0":
                return "0"
            return str(int(currentScreenValue) * int(temp))
        case _ if "/" in input:
            temp = input.replace("/", "")
            if temp == "0":
                return "0"
            return str(floor(int(currentScreenValue) / int(temp)))
        case _ if "->" in input:
            temp = input.split("->")
            tempReplace = currentScreenValue.replace(temp[0], temp[1])
            return tempReplace
        case "oct":
            return str(oct(int(currentScreenValue)))[2:]
        case "bksp":
            temp = currentScreenValue[:-1]
            if temp == "" or temp == "0":
                return "0"
            return temp
        case _:
            return currentScreenValue

sumList = []

def GetAllPermutations(instructions, depth):
    from itertools import permutations
    permutations = list(permutations(instructions, depth))
    return permutations

from itertools import product
perm1 = list(product(instructions, repeat=1))
perm2 = list(product(instructions, repeat=2))
perm3 = list(product(instructions, repeat=3))
perm4 = list(product(instructions, repeat=4))
perm5 = list(product(instructions, repeat=5))
perm6 = list(product(instructions, repeat=6))
perm7 = list(product(instructions, repeat=7))
perm8 = list(product(instructions, repeat=8))
perm9 = list(product(instructions, repeat=9))
perm10 = list(product(instructions, repeat=10))

def RunPermutations(permutations):
    resultList = []
    for perm in permutations:
        currentScreenValue = "0"
        #print(perm)
        for instruction in perm:
            instruction = instruction.strip("[").strip("]")
            newValue = ApplyInstruction(instruction, currentScreenValue)
            if int(newValue) < 10000:
                currentScreenValue = newValue
        #print(f"Current screen value after applying {perm}: {currentScreenValue}")
        resultList.append(int(currentScreenValue))
    return resultList

sumList.extend(RunPermutations(perm1))
sumList.extend(RunPermutations(perm2))
sumList.extend(RunPermutations(perm3))
sumList.extend(RunPermutations(perm4))
sumList.extend(RunPermutations(perm5))
sumList.extend(RunPermutations(perm6))
sumList.extend(RunPermutations(perm7))
sumList.extend(RunPermutations(perm8))
sumList.extend(RunPermutations(perm9))
sumList.extend(RunPermutations(perm10))

#print(perm2)
#print(type(sumList))
sumList = list(set(sumList))

for item in sumList:
    print(f"Sum of all numbers in the instructions: {item}")

print(f"Total unique sums: {sum(sumList)}")