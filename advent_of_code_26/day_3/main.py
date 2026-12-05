def is_location_square_top_left_corner(
    point1: tuple[int, int], point2: tuple[int, int], grid: list[list[bool]]
) -> bool:
    x1, y1 = point1
    x2, y2 = point2
    v = (x2 - x1, y2 - y1)
    n_rows, n_cols = len(grid), len(grid[0])
    x, y = x1, y1
    for _ in range(4):
        x_diff, y_diff = v
        if not (0 <= x + x_diff < n_rows) or not (0 <= y + y_diff < n_cols) or grid[x + x_diff][y + y_diff] is False:
            return False
        x, y = x + x_diff, y + y_diff
        v = (y_diff, -x_diff)  # rotate vector 90 degrees clockwise
    return True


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


def scan_forest(forest: list[list[bool]], angled_squares=False) -> int:
    tree_squares = 0
    n_rows = len(forest)
    n_cols = len(forest[0])
    trees = []
    for i in range(n_rows):
        for j in range(n_cols):
            if forest[i][j]:
                trees.append((i, j))
    for i in range(len(trees)):
        for j in range(i + 1, len(trees)):
            point1, point2 = trees[i], trees[j]
            condition1 = (point2[1] == point1[1]) if not angled_squares else (point2[1] >= point1[1])
            if condition1 and point2[0] > point1[0]:
                is_square = is_location_square_top_left_corner(point1, point2, forest)
                tree_squares += is_square
    return tree_squares


if __name__ == "__main__":
    with open("advent_of_code_26/day_3/forest.txt") as f:
        f = create_forest(f.readlines())
    print(scan_forest(f, False))
    print(scan_forest(f, True))
