from collections import Counter
dict = {}
with open ("input.txt") as text:
    for line in text:
        dict[line] = dict.get(line, 0) + 1

ctr = Counter(dict)
ctr = ctr.most_common(3)
siffror = []
for str, ct in ctr:
    siffror.append(int(str))
print(siffror)
prod = 1
for siffr in siffror:
    prod = prod * siffr
print(prod)

ctr = Counter(dict)
ctr = ctr.most_common()
lvs = [ctr[-1], ctr[-2], ctr[-3]]
print(lvs)
prod2 = 1
for siffr, cts in lvs:
    prod2 *= int(siffr)
print(prod2)