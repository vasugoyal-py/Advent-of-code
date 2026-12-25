
from collections import Counter

def return_len():
    with open(r"2026\Day - 2\input.txt", "r") as f:
        st = f.read().strip()

    dic = Counter(st)

    col = ["r", "o", "y", "g", "b", "v"]

    pos = 0 
    count = 0

    while sum(dic.values()) > 0:

        for distance in range(6, 0, -1):
            next_pos = (pos + distance) % 6
            colour = col[next_pos]

            if dic[colour] > 0:
                count += distance
                dic[colour] -= 1
                pos = next_pos
                break

    return count


print(return_len())
