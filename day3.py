map = []
with open('input3.txt') as file:
    for line in file:
        map.append(line)

def nbr_of_sqrs(map):
    nbr_squares = 0
    for list_ind, str in enumerate(map):
        for str_ind, char in enumerate(list(str)):
            if char == '#':
                #Check same row to the right for more #
                for str_ind2, char2 in enumerate(list(str)):
                    dist = 0
                    if char2 == '#' and str_ind2 > str_ind:
                        dist = str_ind2 - str_ind
                        #Check for # in predicted places
                        if list_ind + dist < len(map):
                            if map[list_ind + dist][str_ind] == '#' and map[list_ind + dist][str_ind2] == '#':
                                
                                nbr_squares += 1
    return nbr_squares

print(nbr_of_sqrs(map))

def nbr_of_sqrs_w_rot(map):
    #not-rotated ones:
    nbr_squares = nbr_of_sqrs(map)
    #rotated ones
    for list_ind, str in enumerate(map):
            for str_ind, char in enumerate(list(str)):
                if char == '#':
                    #Find # further down in list, that is to the right of the first #.
                    for list_ind2, str2 in enumerate(map):
                        if list_ind2 > list_ind:
                            for str_ind2, char2 in enumerate(list(str2)):
                                if char2 == '#' and str_ind2 > str_ind:
                                    h_dist = str_ind2 - str_ind
                                    v_dist = list_ind2 - list_ind
                                    #check if # in calculated places
                                    if list_ind + h_dist < len(map) and list_ind2 + h_dist < len(map) and str_ind - v_dist >= 0 and str_ind2 - v_dist >= 0:
                                        if map[list_ind + h_dist][str_ind - v_dist] == '#' and map[list_ind2 + h_dist][str_ind2 - v_dist] == '#':
                                            nbr_squares += 1
    return nbr_squares

print(nbr_of_sqrs_w_rot(map))