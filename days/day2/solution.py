from collections import defaultdict


with open("./data.txt", "r") as f:
    letters = f.read().strip()

pattern = "roygbv"
to_dist = {v: k for k, v in enumerate(pattern)}

pattern_2 = "rvbgyo"

def pt1():
    cur = 0
    total = 0

    for letter in letters:
        dist_to_r = to_dist[letter]
        if dist_to_r > cur:
            total += dist_to_r - cur
        else:
            total += dist_to_r - cur + 6
        cur = dist_to_r

    print(total)

def pt2():
    cnt = defaultdict(int)
    for l in letters:
        cnt[l] += 1

    cur = 0
    total = 0
    for letter in pattern_2:
        l_cnt = cnt.get(letter, 0)
        if l_cnt == 0:
            continue
        dist_to_r = to_dist[letter]
        if dist_to_r > cur:
            total += dist_to_r - cur
        else:
            total += dist_to_r - cur + 6
        total += (l_cnt - 1) * 6
        cur = dist_to_r

    print(total)


pt1()
pt2()
