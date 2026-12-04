solutionDictionary = { }

with open("program.txt", "r") as file:
    program = list(file.read())

# Add each character to a dictionary with its occurrence count
for char in program:
    if char in solutionDictionary:
        solutionDictionary[char] += 1
    else:
        solutionDictionary[char] = 1

#define function that removes character from solutionDictionary
def removeCharacterFromSolutionDictionary(letter):
    if letter in solutionDictionary:
        del solutionDictionary[letter]

#foreach occurence of r in solutionDictionary, add 6 to the distance

distance = 0

#define function that given a string and a letter returns the index of the first occurrence of that letter
def getFirstIndex(currentLetter, letter):
    baseString = "roygbvroygbv"
    # Reduce the string to start from the index of current
    startIndex = baseString.find(currentLetter)
    substring = baseString[startIndex:]
    return substring.find(letter)

currentLetter = "r"

#while there are still letters in solutionDictionary
while solutionDictionary:
    if currentLetter in solutionDictionary:
        distance += solutionDictionary[currentLetter] * 6
    removeCharacterFromSolutionDictionary(currentLetter)
    maxIndex = -1
    for letter in solutionDictionary:
        index = getFirstIndex(currentLetter, letter)
        if index > maxIndex:
            maxIndex = index
            competingLetter = letter
    currentLetter = competingLetter
    # Reduce the found letter by one in SolutionDictionary
    if currentLetter in solutionDictionary:
        solutionDictionary[currentLetter] -= 1
        if solutionDictionary[currentLetter] == 0:
            removeCharacterFromSolutionDictionary(currentLetter)
    # Don't add maxIndex if it's -1
    if maxIndex != -1:
        distance += maxIndex

print(distance)

print(getFirstIndex("r", "b"))