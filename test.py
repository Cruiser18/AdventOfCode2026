testInput = "y??"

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

print(GetAllPermutations(testInput))