#read in the content of testInput.txt as a 2D list
with open("input.txt") as f:
    data = [list(line.strip()) for line in f.readlines()]

numSquares = 0

#go through each row and check for the character #
rowIndex = -1
for row in data:
    rowIndex += 1
    char_index = -1
    for char in row:
        char_index += 1
        print(char)
        print(rowIndex, row, "char_index:", char_index)
        if char == "#":
            
            # Check for another # on the same row. Note the index of the found # and the index difference
            for next_char_index in range(char_index + 1, len(row)):
                if row[next_char_index] == "#":
                    horizontal_index_diff = -1
                    vertical_index_diff = -1
                    found_horizontal_character_index = -1

                    horizontal_index_diff = next_char_index - char_index
                    found_horizontal_character_index = next_char_index
                    print("Found another # at row:", rowIndex, "col:", next_char_index, "index difference:", horizontal_index_diff)

                    #if horizontal_index_diff is -1, then break
                    if horizontal_index_diff == -1:
                        print("Horizontal index difference is -1, breaking.")
                        break
                    
                    #Ensure that we do not check outside the bounds of the data
                    if rowIndex + horizontal_index_diff >= len(data):
                        print("Row index out of bounds, skipping.")
                        continue
                    if char_index + horizontal_index_diff >= len(row):
                        print("Column index out of bounds, skipping.")
                        continue
                    if data[rowIndex + horizontal_index_diff][char_index] == "#":
                        print("Found vertical match at row:", rowIndex + horizontal_index_diff, "col:", char_index)
                        if data[rowIndex + horizontal_index_diff][char_index + horizontal_index_diff] == "#":
                            print("Found complete square at top-left row:", rowIndex, "col:", char_index)
                            numSquares += 1

                    
            
print("Total squares found:", numSquares)