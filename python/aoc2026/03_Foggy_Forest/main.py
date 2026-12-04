def main():
    file_content = read_file("input.txt")

    print(get_squares(file_content))


def read_file(filename: str) -> str:
    with open(filename, "r") as f:
        return f.read().split("\n")


def get_squares(grid: list[str]) -> int:
    result = 0

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == ".":
                continue

            ii = i
            while ii < len(grid):
                jj = j + 1
                while jj < len(grid[0]):
                    if grid[ii][jj] == "#" and check_square(grid, i, j, ii, jj):
                        result += 1
                    jj += 1

                ii += 1

    return result


def check_square(grid: list[str], i: int, j: int, ii: int, jj: int):
    lj = ii - i
    li = jj - j

    if ii + li >= len(grid) or j - lj < 0:
        return False

    if grid[i + li][j - lj] == "." or grid[ii + li][jj - lj] == ".":
        return False

    return True


if __name__ == "__main__":
    main()
