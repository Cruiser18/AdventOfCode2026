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

dict = {}

# print number of lines
print(f"Number of lines: {len(data.splitlines())}")

linesProcessed = 0

for line in data.splitlines():
    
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
        for i, letter in enumerate(perm):
            if resultFound:
                resultFound = False
                break
            if line[i] == "?":
                for color in colors:
                    temp_line = perm[:i] + color + perm[i+1:]
                    for j in range(1, len(temp_line) + 1):
                        pattern = temp_line[:j]
                        
                        result = is_repeating_pattern(temp_line, pattern)
                        dict[(temp_line, pattern)] = result

                        if (result):
                            smallest_pattern_length = len(pattern)
                            resultFound = True
                            break
            else:
                for j in range(1, len(perm) + 1):
                    pattern = perm[:j]

                    if (perm, pattern) in dict:
                        if dict[(perm, pattern)]:
                            smallest_pattern_length = len(pattern)
                            resultFound = True
                        break

                    result = is_repeating_pattern(perm, pattern)
                    dict[(perm, pattern)] = result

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