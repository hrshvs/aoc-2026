with open("input.txt", "r") as file:
    barcode_list = file.read().splitlines()     # for part 1

merged_barcode = "".join(barcode_list)          # for part 2

def barcode_scanner(barcode_list):
    summation = 0

    for barcode in barcode_list:        # iterating over each barcode in the list
        barcode = barcode.strip("?")

        if len(barcode) == 0:           # returning 1 as min. character for empty barcode
            summation += 1
            continue

        indices = {}        # storing all the indices of all the colors
        for i in range(len(barcode)):
            if barcode[i] in indices:
                indices[barcode[i]].append(i)
            elif barcode[i] != "?":
                indices[barcode[i]] = [i]

        remainder = set()   # storing the remainders of all the indices
        minchar = len(indices)      # assuming initial min char to be the no. of unique colors
        while minchar < len(barcode):
            remainder = set()
            for ind in indices.values():
                rem = {n % minchar for n in ind}
                for m in rem:
                    if m in remainder:
                        break
                else:
                    remainder.update(rem)
                    continue
                break
            else:
                break
            minchar += 1
        summation += minchar

    return summation

print(barcode_scanner(barcode_list))        # part 1
print(barcode_scanner([merged_barcode]))    # part 2
