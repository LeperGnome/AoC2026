with open("./data.txt", "r") as f:
    data = f.read().strip()

M = data.split("\n")

maxx = len(M[0])
maxy = len(M)

def is_edge(x: int, y: int) -> bool:
    return M[y][x] == "#"

def find_sqares1(x: int, y: int) -> int:
    # x, y is the coordinate of the top-left edge

    if M[y][x] == ".":
        return 0

    max_side = min(maxx-x, maxy-y)
    cnt = 0

    for inc in range(1, max_side):
        if (
            is_edge(x+inc, y) 
            and is_edge(x, y+inc)
            and is_edge(x+inc, y+inc)
        ):
            cnt += 1

    return cnt

def find_sqares2(x: int, y: int) -> int:
    # x, y is the top-left "anchor point"

    max_side = min(maxx-x, maxy-y)
    cnt = 0

    for inc in range(1, max_side):
        for rot in range(inc):
            if (
                    is_edge(x+rot, y) 
                and is_edge(x+inc, y+rot) 
                and is_edge(x+inc-rot, y+inc)
                and is_edge(x, y+inc-rot)
            ):
                # print(f"Anchor: {x=}, {y=}")
                # print(f"{inc=}, {rot=}")
                # print(
                #     (x+rot, y),
                #     (x+inc, y+rot),
                #     (x+inc-rot, y+inc),
                #     (x, y+inc-rot),
                # )
                # print(f"------------------")
                cnt += 1

    return cnt


def pt1():
    total = 0 

    for y in range(maxy):
        for x in range(maxx):
            total += find_sqares1(x, y)

    print(total)
    

def pt2():
    total = 0 

    for y in range(maxy):
        for x in range(maxx):
            total += find_sqares2(x, y)

    print(total)

pt1()
pt2()
