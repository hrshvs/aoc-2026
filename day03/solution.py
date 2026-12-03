with open("input.txt", "r") as file:
    forest = file.read().splitlines()

length = len(forest)

count = 0
rotcount = 0

for i in range(length):     # iterating through each row
    j = forest[i].find('#')

    while j != -1:      # iterating through each tree in ith row

        # TO FIND GRID-ALIGNED TREES

        vertH = forest[i].find('#', j+1)
        while vertH != -1 and i + vertH - j < length:   # iterating over trees after jth position in ith row

            try:    # checking if there exist trees corresponding to (i, j) and (i, vertH)
                if forest[i + vertH - j][j] == '#' and forest[i + vertH - j][vertH] == '#':
                    count += 1
            except IndexError:
                break

            vertH = forest[i].find('#', vertH+1)


        # TO FIND ROTATED TREES

        for subi in range(i+1, min(length, i+j+1)):     # iterating over next j rows
            vertR = forest[subi].find('#', j+1)

            while vertR != -1 and subi + vertR - j < length:    # iterating over next (length - subi) elements of subi row
                try:    # checking if there exist trees corresponding to (i, j) and (subi, vertR)
                    if forest[subi + vertR - j][vertR - subi + i] == '#' and forest[vertR - j + i][j - subi + i] == '#':
                        rotcount += 1
                except IndexError:
                    break

                vertR = forest[subi].find('#', vertR+1)

        j = forest[i].find('#', j+1)

print(count)
print(rotcount + count)
