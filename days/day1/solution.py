from collections import defaultdict
from math import prod

ids = []

with open("./data.txt", "r") as f:
    ids = [int(i.strip()) for i in f.readlines()]

# I know I can use Counter... what's the fun of it?

cnt = defaultdict(int)

for idx in ids:
    cnt[idx] += 1

def get_top3(reverse: bool):
    print(
        prod( 
            [
                k for k, v in 
                sorted(
                    [(k, v) for k, v in cnt.items()],
                    reverse=reverse,
                    key=lambda x: x[1]
                )[:3]
            ]
        )
    )

def pt1():
    get_top3(reverse=True)

def pt2():
    get_top3(reverse=False)

pt1()
pt2()
