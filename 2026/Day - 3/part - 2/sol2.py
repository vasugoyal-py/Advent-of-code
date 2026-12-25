
def check_row(grid: list[list], row_no: int, col_no: int, squares: set) -> int:
    rows = len(grid)
    cols = len(grid[0])

    for r2 in range(rows):
        for c2 in range(cols):
            if (r2, c2) == (row_no, col_no):
                continue

            if grid[r2][c2] != '#':
                continue

            dr = r2 - row_no
            dc = c2 - col_no

            for sign in (1, -1):
                r3 = row_no - sign * dc
                c3 = col_no + sign * dr

                r4 = r2 - sign * dc
                c4 = c2 + sign * dr

                if (0 <= r3 < rows and 0 <= c3 < cols and
                    0 <= r4 < rows and 0 <= c4 < cols):

                    if (grid[r3][c3] == '#' and
                        grid[r4][c4] == '#'):

                        squares.add(frozenset({
                            (row_no, col_no),
                            (r2, c2),
                            (r3, c3),
                            (r4, c4)
                        }))


def verifyforest():
    with open(r"C:\Users\HP\Desktop\Work related\Advent of code\2026\Day - 3\input.txt", "r") as f:
        grid = [list(line.strip()) for line in f]

    squares = set()

    for row_no, row in enumerate(grid):
        for col_no, char in enumerate(row):
            if char == '.':
                continue

            check_row(grid, row_no, col_no, squares)

    print(len(squares))


verifyforest()
