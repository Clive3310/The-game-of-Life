import main

ROWN, COLN = 20, 20
CELL_SIZE = 20
BORDER_WIDTH = 1
BASE_WORLD = [[0 for _ in range(ROWN)] for __ in range(COLN)]
BOTTOM_SIZE = 40


def printing(l):
    for row in l:
        print(*["@" if i else "_" for i in row], sep=" ")


def nextstep(l):
    temp = [[0 for _ in range(COLN)] for __ in range(ROWN)]
    for row in range(ROWN):
        for col in range(COLN):
            c = 0
            for y in range(row - 1, row + 2):
                for x in range(col - 1, col + 2):
                    x, y = x % COLN, y % ROWN
                    if (x, y) == (col, row):
                        continue
                    if l[y][x]:
                        c += 1

            if c in (2, 3) and l[row][col]:
                temp[row][col] = 1
            elif c == 3:
                temp[row][col] = 1

    return temp


if __name__ == "__main__":
    main.main()
