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
    
    while (len(extendedSeed)) < password_start + password_length:
        print (f"\nCounter: {counter}")
        print(f"\nExtended Seed: {extendedSeed}")
        letters = extendedSeed[counter:counter + counter + 1]
        print(f"Letters to reverse: {letters}")
        #extendedSeed = extendedSeed[len(letters):]
        print(f"After discarding letters, Extended Seed: {extendedSeed}")
        extendedSeed += reverse_string(letters)
        print(f"After reversing letters, Extended Seed: {extendedSeed}")
        #if counter > 0:
        #    extendedSeed = extendedSeed[counter + 1:]
        #else:
        #    extendedSeed = extendedSeed[counter:]
        print(f"After discarding letters, Extended Seed: {extendedSeed}")
        counter += 1
        if counter == 200:
            break

        
    print(f"Extended seed: {extendedSeed}")
    print(f"Password start: {password_start}, Password length: {password_length}")
    return extendedSeed[password_start - counter:(password_start - counter) + password_length]

result = CalculatePassword(seed)
print(f"Result: {result} | Should be 'dceacbed'")