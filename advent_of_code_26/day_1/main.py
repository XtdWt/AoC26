def create_frequency_counter(data: list[str]) -> dict[int, list[str]]:
    counter = {}
    for num in data:
        counter[num] = counter[num] + 1 if num in counter else 1
    freq_counter = {}
    for num, freq in counter.items():
        if freq in freq_counter:
            freq_counter[freq].append(num)
        else:
            freq_counter[freq] = [num]
    return freq_counter


def multiply_most_frequent(data: list[str]) -> int:
    freq_counter = create_frequency_counter(data)
    most_frequent = []
    max_freq = max(freq_counter)
    while len(most_frequent) < 3:
        if max_freq not in freq_counter:
            max_freq -= 1
            continue
        val = freq_counter[max_freq].pop()
        most_frequent.append(val)
        if len(freq_counter[max_freq]) == 0:
            max_freq -= 1
    result = 1
    for num in most_frequent:
        result *= int(num)
    return result


def multiply_least_frequent(data: list[str]) -> int:
    freq_counter = create_frequency_counter(data)
    least_frequent = []
    min_freq = min(freq_counter)
    while len(least_frequent) < 3:
        if min_freq not in freq_counter:
            min_freq += 1
            continue
        val = freq_counter[min_freq].pop()
        least_frequent.append(val)
        if len(freq_counter[min_freq]) == 0:
            min_freq += 1
    result = 1
    for num in least_frequent:
        result *= int(num)
    return result


if __name__ == "__main__":
    with open(r"src\advent_of_code_26\numbers.txt") as f:
        data = [num.strip() for num in f.readlines()]
    print(multiply_least_frequent(data))
    print(multiply_least_frequent(data))
