import itertools as it
def return_top_3():
    lis = []
    with open(r"2026\Day - 1\input.txt", "r") as f:
        for line in  f:
            lis.append(line.strip())

    dic = {}
    for i in lis:
        if i not in dic:
            dic[i] = 1
        else:
            dic[i] += 1
    dic = dict(sorted(dic.items(), key= lambda x: x[1], reverse=False))
    lis2 = list(map(int, it.islice(dic, 3)))
    ret = 1
    for i in lis2:
        ret *= i
    return ret
print(return_top_3())
