def is_location_square_top_left_corner(point: tuple[int, int], side_length: int, grid: list[list[bool]]) -> bool:
    x, y = point
    side_length -= 1
    if grid[x][y] is False:
        return False
    if x + side_length >= len(grid) or y + side_length >= len(grid[0]):
        return False
    return grid[x + side_length][y] and grid[x][y + side_length] and grid[x + side_length][y + side_length]


def create_forest(txt: list[str]) -> list[list[bool]]:
    outer = []
    for line in txt:
        inner = []
        for c in line:
            if c == "#":
                inner.append(True)
            elif c == ".":
                inner.append(False)
            else:
                pass
        outer.append(inner)
    return outer


def scan_forest(forest: list[list[bool]]) -> int:
    tree_squares = 0
    n_rows = len(forest)
    n_cols = len(forest[0])
    for i in range(n_rows):
        for j in range(n_cols):
            for n in range(2, n_cols - j + 1):
                is_tree_location = is_location_square_top_left_corner((i, j), n, forest)
                if is_tree_location:
                    print(i, j, n)
                    tree_squares += 1
    return tree_squares


if __name__ == "__main__":
    # with open("advent_of_code_26/day_3/forest.txt") as f:
    #     f = create_forest(f.readlines())
    f = create_forest(
        [
            "#.#.#",
            ".....",
            "#.#.#",
            ".....",
            "#.#.#",
        ]
    )
    # print(f[0])
    # f = create_forest(
    #     [
    #         ".##..",
    #         ".##.#",
    #         ".....",
    #         "#.##.",
    #         "..##.",
    #     ]
    # )
    print(scan_forest(f))
