PATTERN = 'roygbv'

def calc_step(new, current):
    new_pos = PATTERN.index(new)
    current_pos = PATTERN.index(current)
    if new_pos > current_pos:
        increment = new_pos - current_pos
    elif new_pos == current_pos:
        increment = 6
    else:
        increment = new_pos - current_pos + 6
    return increment

def calc_program(path_str):
    distance = 0
    current_pos = 'r'

    for c in path_str:
        if c == '\n':
            break
        distance += calc_step(c, current_pos)
        current_pos = c
    return distance


def calc_max_distance(program_str: str):
    total = 0
    current_idx = 0
    counts = {c: program_str.count(c) for c in PATTERN}
    result = []

    for _ in range(len(program_str)):
        for d in range(6, 0, -1):
            next_idx = (current_idx + d) % 6
            color = PATTERN[next_idx]
            if counts[color] > 0:
                counts[color] -= 1 
                total += d
                result.append(color)
                current_idx = next_idx
                break

    return ''.join(result), total


if __name__ == '__main__':
    with open('./2026/input/day2.txt') as f:
        path = f.read().strip()
    
    answer1 = calc_program(path)
    print(answer1)

    path2, total2 = calc_max_distance(path)
    print(calc_program(path2), total2)