def main():
    file_content = read_file("input.txt")

    print(get_squares(file_content))


def read_file(filename: str) -> str:
    with open(filename, "r") as f:
        return f.read().split("\n")


def get_squares(grid: list[str]) -> int:
    result = 0
    print(grid)

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == ".":
                continue

            jj = j + 1
            while jj < len(grid[0]):
                if grid[i][jj] == "#":
                    l = jj - j
                    if check_square(grid, l, i, jj):
                        result += 1
                jj += 1

    return result


def check_square(grid: list[str], l: int, i: int, jj: int):
    if i + l >= len(grid):
        return False

    if grid[i + l][jj] == "." or grid[i + l][jj - l] == ".":
        return False

    return True


if __name__ == "__main__":
    main()
