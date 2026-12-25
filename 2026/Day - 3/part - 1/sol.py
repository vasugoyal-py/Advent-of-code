def check_row(grid: list[list], row_no: int, col_no: int) -> int:
    rows = len(grid)
    cols = len(grid[0])

    count = 0

    for i in range(col_no + 1, cols):
        distance = i - col_no

        if row_no + distance >= rows:
            break

        if (grid[row_no][i] == '#' and
            grid[row_no + distance][col_no] == '#' and
            grid[row_no + distance][i] == '#'):

            count += 1

    return count


def verifyforest():
    with open(r"C:\Users\HP\Desktop\Work related\Advent of code\2026\Day - 3\input.txt", "r") as f:
        grid = [list(line.strip()) for line in f]

    total = 0

    for row_no, row in enumerate(grid):
        for col_no, char in enumerate(row):
            if char == '.':
                continue

            total += check_row(grid, row_no, col_no)

    print(total)


verifyforest()  