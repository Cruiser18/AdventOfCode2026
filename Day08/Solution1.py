with open("testInput.txt", "r") as file:
    data = file.read()

instructions = data.splitlines()

seed = instructions[0].split(": ")[1]
password_start = int(instructions[1].split(": ")[1])
password_length = int(instructions[2].split(": ")[1])

#print(f"Seed: {seed}")
#print(f"Password start: {password_start}")
#print(f"Password length: {password_length}")

# function that can reverse a string
def reverse_string(s):
    return s[::-1]

def CalculatePassword(extendedSeed):
    counter = 0
    while len(extendedSeed) < password_start + password_length:
        letters = extendedSeed[counter:counter + counter + 1]
        extendedSeed += reverse_string(letters)
        counter += 1
    #print(f"Extended seed: {extendedSeed}")
    return extendedSeed[password_start-1:password_start-1 + password_length]

result = CalculatePassword(seed)
print(result)