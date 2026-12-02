def main():
    file_content = read_file("input.txt")
    print(get_distance(file_content))


def read_file(filename: str) -> str:
    with open(filename, "r") as f:
        return f.read()


def get_distance(file_content: str) -> int:
    aux = "roygbv"
    dd = {}
    for i in range(len(aux)):
        dd[(aux[i], aux[i])] = len(aux)
        for j in range(i + 1, len(aux)):
            dd[(aux[i], aux[j])] = j - i
            dd[(aux[j], aux[i])] = (len(aux) + i) - j

    result = 0
    init = "r"
    for c in file_content:
        result += dd[(init, c)]
        init = c

    return result


if __name__ == "__main__":
    main()
