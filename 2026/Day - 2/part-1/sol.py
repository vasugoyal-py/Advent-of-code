from itertools import cycle as c
def return_len():
    with open(r"2026\Day - 2\input.txt", "r") as f:
        
        for i in f:
            st = i
        lis = list(st)

    # x = "obbvb"
    # lis = list(x)
    # print(lis)

    col = ["r", "o", "y", "g", "b", "v"]
    count = 0
    point = c(col)
    next(point)

    for i in lis:
        while True:
            current = next(point)

            if current != i:
                count += 1
                continue
            else:
                count += 1
                break
    return count
            
print(return_len())