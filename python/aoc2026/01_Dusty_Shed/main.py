from collections import Counter


def main():
    file_content = read_file("input.txt")
    # print(get_most_common_id(file_content))
    print(optimized(file_content))


def read_file(filename: str) -> str:
    with open(filename, "r") as f:
        return f.read()


def get_most_common_id(file_content: str) -> int:
    d = Counter(file_content.split("\n"))
    aux = []

    for k, v in d.items():
        aux.append((v, k))

    # aux.sort(reverse=True) # Part 1
    aux.sort()

    result = 1
    for _, v in aux[0:3]:
        result *= int(v)

    return result


def optimized(file_content: str) -> int:
    d = Counter(file_content.split("\n"))
    result = 1
    for v, _ in d.most_common(3):
        result *= int(v)

    return result


if __name__ == "__main__":
    main()
