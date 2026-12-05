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
        #print(char)
        #print(rowIndex, row, "char_index:", char_index)
        if char == "#":
            
            #check each row starting at this characters index until finding another #

            # go through each row starting from the current row index
            horizontalCounter = char_index
            verticalCounter = rowIndex
            for next_row_index in range(rowIndex, len(data)):
                next_row = data[next_row_index]
                for next_char_index in range(char_index + 1, len(next_row)):
                    horizontal_index_diff = -1
                    vertical_index_diff = -1
                    horizontalCounter = next_char_index
                    print("Checking next character at row:", next_row_index, "col:", next_char_index)
                    if next_row[next_char_index] == "#":
                        horizontal_index_diff = next_char_index - char_index
                        vertical_index_diff = next_row_index - rowIndex
                        print("Horizontal index difference:", horizontal_index_diff, "Vertical index difference:", vertical_index_diff)

                    #Ensure that we do not check outside the bounds of the data
                    if rowIndex + horizontal_index_diff >= len(data):
                        print("Row index out of bounds, skipping.")
                        continue
                    if char_index + horizontal_index_diff >= len(row):
                        print("Column index out of bounds, skipping.")
                        continue
                    if char_index - vertical_index_diff < 0:
                        print("Column index out of bounds, skipping.")
                        continue
                    if rowIndex + horizontal_index_diff + vertical_index_diff >= len(data):
                        print("Row index out of bounds for complete square, skipping.")
                        continue
                    if char_index + horizontal_index_diff - vertical_index_diff >= len(row):
                        print("Column index out of bounds for complete square, skipping.")
                        continue
                    # if either horizontal_index_diff or vertical_index_diff is still -1, it means we didn't find a valid next #
                    if horizontal_index_diff == -1 or vertical_index_diff == -1:
                        print("No valid next # found, skipping.")
                        continue
                    # Check for another # vertically and horizontally using the horizontal and vertical index differences
                    if data[rowIndex + horizontal_index_diff][char_index - vertical_index_diff] == "#":
                        print("Found vertical match at row:", rowIndex + horizontal_index_diff, "col:", char_index - vertical_index_diff)
                        if data[rowIndex + horizontal_index_diff + vertical_index_diff][char_index + horizontal_index_diff - vertical_index_diff] == "#":
                            print(rowIndex, horizontal_index_diff, vertical_index_diff)
                            print(char_index, horizontal_index_diff, vertical_index_diff)
                            print("Found complete square at top-left row:", rowIndex, "col:", char_index)
                            numSquares += 1

                    
            
print("Total squares found:", numSquares)