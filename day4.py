barcodes = []
with open ('input4.txt') as file:
    for line in file:
        barcodes.append(line.strip())

def nbrofinstrs(barcodes):
    total_nbr = 0
    for barcode in barcodes:
        for instr in range(1, len(barcode) + 1): #we test lengths of instr
            works = True
            for i in range(instr): #check if it works for the characters in instr
                check = set(barcode[i::instr])
                check.discard('?')
                if len(check) > 1:
                    works = False
                    break
            if works:
                total_nbr += instr
                break
    return total_nbr

print(nbrofinstrs(barcodes))

long_barcode = []
string = ''
for line in barcodes:
    string = string + line
long_barcode.append(string)

print(nbrofinstrs(long_barcode))
