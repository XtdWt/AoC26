PATTERN = {letter: index for index, letter in enumerate("roygbv")}


def calculate_distance(start, end) -> int:
    start_idx = PATTERN[start]
    end_idx = PATTERN[end]
    if start_idx < end_idx:
        return end_idx - start_idx
    else:
        return len(PATTERN) - start_idx + end_idx


def get_total_distance(marks: str) -> int:
    total = 0
    current = "r"
    for mark in marks:
        total += calculate_distance(current, mark)
        current = mark
    return total


def maximise_distance(marks: str) -> int:
    counts = {letter: 0 for letter in "roygbv"}
    for mark in marks:
        counts[mark] += 1

    total = 0
    current = "r"
    j = 0
    n = len(marks)
    while j < n:
        current_idx = PATTERN[current]
        for i in range(0, len(PATTERN)):
            next = "roygbv"[(current_idx - i) % len(PATTERN)]
            if counts[next] > 0:
                counts[next] -= 1
                break
        total += calculate_distance(current, next)
        current = next
        j += 1
    return total


if __name__ == "__main__":
    with open("advent_of_code_26/day_2/path.txt") as f:
        path = f.read()
        print(path)
    print(get_total_distance(path.strip()))
    print(maximise_distance(path.strip()))
