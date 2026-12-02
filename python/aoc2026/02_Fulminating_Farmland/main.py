def main():
    file_content = read_file("input.txt")

    aux = "roygbv"
    dd = {}
    for i in range(len(aux)):
        dd[(aux[i], aux[i])] = len(aux)
        for j in range(i + 1, len(aux)):
            dd[(aux[i], aux[j])] = j - i
            dd[(aux[j], aux[i])] = (len(aux) + i) - j

    program = custom_order(file_content)
    print(get_distance(program, dd))


def read_file(filename: str) -> str:
    with open(filename, "r") as f:
        return f.read()


def custom_order(program: str):
    order = {color: i for i, color in enumerate("rvbgyo")}
    return "".join(sorted(program, key=order.__getitem__))


def get_distance(program: str, dd: dict) -> int:
    result = 0
    init = "r"
    for c in program:
        result += dd[(init, c)]
        init = c

    return result


if __name__ == "__main__":
    main()
