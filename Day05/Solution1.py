from math import floor

with open("testInput.txt", "r") as file:
    data = file.read()

instructions = data.split(" ")

def ApplyInstruction(input, currentScreenValue):
    print(f"Applying instruction: {input} to currentScreenValue: {currentScreenValue}")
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

def GetAllPermutations(instructions, depth):
    from itertools import permutations
    permutations = list(permutations(instructions, depth))
    return permutations

sum = 0

perm1 = GetAllPermutations(instructions, 1)
perm2 = GetAllPermutations(instructions, 2)
perm3 = GetAllPermutations(instructions, 3)

def RunPermutations(permutations):
    innerSum = 0
    for perm in permutations:
        currentScreenValue = "0"
        print(perm)
        for instruction in perm:
            instruction = instruction.strip("[").strip("]")
            currentScreenValue = ApplyInstruction(instruction, currentScreenValue)
        print(f"Current screen value after applying {perm}: {currentScreenValue}")
        innerSum += int(currentScreenValue)
    return innerSum

sum += RunPermutations(perm1)
sum += RunPermutations(perm2)
sum += RunPermutations(perm3)

print(f"Sum of all numbers in the instructions: {sum}")