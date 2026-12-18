from pathlib import Path

TREE = '#'

def get_grid(map_str: str):
    lines = map_str.splitlines()
    grid = {}
    tree_rows = [[] for _ in range(len(lines))]
    for i, line in enumerate(lines):
        for j, v in enumerate(line):
            grid[(i,j)] = v
            if v == TREE:
                tree_rows[i].append((i,j))
                
    return grid, tree_rows


def get_trees(grid: dict):
    trees = {}
    for k, v in grid.items():
        if v == TREE:
            trees[k] = TREE
    return trees


def part1(tree_rows, trees):
    squares_count = 0
    #keys for trees dict are tuples (i, j)
    for i, row in enumerate(tree_rows):
        for tree_idx, tree_locn in enumerate(row):
            trees_to_right = row[tree_idx + 1:]
            for next_tree in trees_to_right:
                distance = next_tree[1] - tree_locn[1]
                lower_left = (tree_locn[0] + distance, tree_locn[1])
                lower_right = (next_tree[0] + distance, next_tree[1])
                squares_count += 1 if (lower_left in trees and lower_right in trees) else 0
        

    return squares_count


if __name__ == "__main__":
    filename = './2026/input/day3.txt'
    map_str = Path(filename).read_text().strip()

    grid, tree_rows = get_grid(map_str)
    trees = get_trees(grid)


    print(len(grid.keys()))
    print(len(trees.keys()))

    print("Part 1:", part1(tree_rows, trees))


    #print("Part 2:", part2(map))