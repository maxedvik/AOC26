with open("input2.txt") as page:
    for text in page:
        instruction = text


def order(s):
    optimal = 'rvbgyo'
    for i, char in enumerate(optimal):
        if s == char:
            return i
    
opt_instruction = list(instruction)
opt_instruction.sort(key=order)

# instruction = 'vvvvvv'
def distance(instruction):
    total_dist = 0
    loop = ['r', 'o', 'y', 'g', 'b', 'v']
    index = 0
    for target in instruction:
        this_dist = 0
        for ind, letter in enumerate(loop):
            if letter == target:
                if ind <= index:
                    this_dist = 6 - index + ind
                    index = ind
                else:
                    this_dist = np.abs(ind - index)
                    index = ind
        total_dist += this_dist
        # print(total_dist)
    print(total_dist)

distance(instruction)
distance(opt_instruction)



