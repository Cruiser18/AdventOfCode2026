with open("input.txt", "r") as file:
    data = file.read()

# Foreach line in the data, find the least amount of instructions needed to complete the line

totalInstructions = 0

colors = ["r", "o", "y", "g", "b", "v"]

#find out if rgb is a repeating pattern in rgbrgbrgbr including the leftover letters
def is_repeating_pattern(main_str, pattern):
    repeated = pattern * (len(main_str) // len(pattern))
    leftover = main_str[len(repeated):]
    result = main_str.startswith(repeated) and leftover == pattern[:len(leftover)]
    return result

# Create function that takes a string and returns true if the string only contains "?" or only a single color and the rest is "?", otherwise return false
def isSingleInstructionLine(line):
    # Check if the line only contains "?" or a single color
    if line.count("?") == len(line):
        return True
    for color in colors:
        if line.count(color) == len(line) - line.count("?"):
            return True
    return False

def GetAllPermutations(input):
    colors = ["r", "o", "y", "g", "b", "v"]
    from itertools import product
    permutations = []
    question_marks_count = input.count("?")
    for replacement in product(colors, repeat=question_marks_count):
        temp_line = input
        for color in replacement:
            temp_line = temp_line.replace("?", color, 1)
        permutations.append(temp_line)
    return permutations

# print number of lines
print(f"Number of lines: {len(data.splitlines())}")

linesProcessed = 0

for line in data.splitlines():
    print(f"Processing line: {line}")
    if isSingleInstructionLine(line):
        totalInstructions += 1
        linesProcessed += 1
        continue
    smallest_pattern_length = -1

    from itertools import product
    permutations = []
    question_marks_count = line.count("?")
    for replacement in product(colors, repeat=question_marks_count):
        temp_line = line
        for color in replacement:
            temp_line = temp_line.replace("?", color, 1)
        permutations.append(temp_line)

    # foreach permutation, foreach letter
    for perm in permutations:
        resultFound = False
        
        if resultFound:
            resultFound = False
            break
        
        # Build a temp line one letter at a time based on line. For each letter, check if it is a repeating pattern again the perm. 
        # If it is, break and set the smallest pattern length to the length of the pattern. If it is not, continue to the next letter.
        # If the letter is a "?", replace it with each color and check if it is a repeating pattern against the perm. If it is, break and set the smallest pattern length to the length of the pattern. If it is not, continue to the next letter.

        for j in range(1, len(line) + 1):

            permutationPatterns = GetAllPermutations(line[:j])

            for pattern in permutationPatterns:
                #print(f"Checking pattern: {pattern} against perm: {perm}")
                result = is_repeating_pattern(perm, pattern)
                #print(f"Result: {result}")
                if (result):
                    smallest_pattern_length = len(pattern)
                    resultFound = True
                    break

            

    totalInstructions += smallest_pattern_length
    #print how many lines
    linesProcessed += 1
    print(f"Processed line {linesProcessed} and total instructions {totalInstructions}")
#print(dict)

print(f"Total Instructions: {totalInstructions}")

#15277 was too high