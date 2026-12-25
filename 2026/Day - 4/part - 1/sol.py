def calc_min_instruct(code) -> int:
    n = len(code)
    for i in range(1, n + 1):
        p = ["?"] * i      
        for j in range(n):
            char = code[j]
            if char == "?":
                continue
            if p[j % i] not in ("?",char):
                break
            p[j % i] = char 
        else:
            return(len("".join(p)))
    return("")

def barcode():
    with open(r"C:\Users\HP\Desktop\Work related\Advent of code\2026\Day - 4\input.txt", "r") as f:
        lis = []
        for line in f:
            lis.append(line.strip())

    r = 0
    for i in lis:
        r += calc_min_instruct(i)
    return r

print(barcode())