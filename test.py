from math import floor

with open("day05/testInput.txt", "r") as file:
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

sum = 0

for i in range(len(instructions)):
    currentScreenValue = "0"
    instructions[i] = instructions[i].strip("[").strip("]") 
    print(instructions[i])
    currentScreenValue = ApplyInstruction(instructions[i], currentScreenValue)
    print(f"Current screen value after applying {instructions[i]}: {currentScreenValue}")
    sum += int(currentScreenValue)

    for j in range(i + 1, len(instructions)):
        print(f"Comparing {instructions[i]} with {instructions[j]}")
        instructions[j] = instructions[j].strip("[").strip("]")
        currentScreenValue = ApplyInstruction(instructions[j], currentScreenValue)
        print(f"Current screen value after applying {instructions[i]} and {instructions[j]}: {currentScreenValue}")
        sum += int(currentScreenValue)

        for k in range(j + 1, len(instructions)):
            print(f"Comparing {instructions[i]} with {instructions[j]} and {instructions[k]}")
            instructions[k] = instructions[k].strip("[").strip("]")
            currentScreenValue = ApplyInstruction(instructions[k], currentScreenValue)
            print(f"Current screen value after applying {instructions[i]}, {instructions[j]}, and {instructions[k]}: {currentScreenValue}")
            sum += int(currentScreenValue)

print(f"Sum of all numbers in the instructions: {sum}")