lines = []

with open("./data.txt", "r") as f:
    lines = [l.strip() for l in f.readlines()]


def check_pattern(pattern: str, line: str) -> bool:
    for i in range(len(line)):
        pid = i%len(pattern)
        pch = pattern[pid]
        if line[i] == "?" or pch == "?":
            if line[i] != "?":
                new_pattern = list(pattern)
                new_pattern[pid] = line[i]
                pattern = "".join(new_pattern)
            continue
        if line[i] != pch:
            return False
    return True


def calc_inst(line: str) -> int:
    res = len(line)
    for i in range(len(line)):
        pattern = line[:i+1]
        if check_pattern(pattern, line):
            return i+1
    return res


def pt1():
    total = 0
    for l in lines:
        total += calc_inst(l)
    print(total)


def pt2():
    print(calc_inst("".join(lines)))


pt1()
pt2()
