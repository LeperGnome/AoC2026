type Coord = tuple[int, int]

with open("./data.txt", "r") as f:
    lines = [l.strip() for l in f.readlines()]

known: dict[str, Coord] = {}
transitions = {}
location_names = []

def get_coord(name: str) -> Coord | None:
    if c := known.get(name):
        return c

    t = transitions.get(name, None)

    if t is None:
        return None

    if len(t) == 2:
        f, dep_name = t
        dep_coord = get_coord(dep_name)
        if dep_coord is None:
            return None

        known[dep_name] = dep_coord
        return f(dep_coord)
    if len(t) == 3:
        f, dep_name1, dep_name2 = t
        dep_coord1 = get_coord(dep_name1)
        dep_coord2 = get_coord(dep_name2)

        if dep_coord1 is None or dep_coord2 is None:
            return None

        known[dep_name1] = dep_coord1
        known[dep_name2] = dep_coord2
        return f(dep_coord1, dep_coord2)

    raise ValueError(f"Invalid transition: {t}")


def _between(a: Coord, b: Coord) -> Coord:
    d = (a[0] - b[0], a[1] - b[1])
    dmid = d[0]//2, d[1]//2
    return dmid[0] + b[0], dmid[1] + b[1]


def _make_coord_from(diff: Coord):
    def _coord_from(a: Coord):
        return a[0] + diff[0], a[1] + diff[1]
    return _coord_from


for l in lines:
    name, rest = l.split(" ", 1)
    location_names.append(name)
    if "is at" in rest:
        x, y = rest.lstrip("is at ").strip().split(",")
        c = int(x), int(y)
        known[name] = c
    elif "is between" in rest:
        l, r = rest.lstrip("is between ").strip().split(" and ")
        transitions[name] = (_between, l, r)

    elif "from" in rest:
        raw_coords, from_pt = rest.lstrip("is ").strip().split(" from ")
        diff = tuple(map(int, raw_coords.strip().split(",", 1)))
        transitions[name] = (_make_coord_from(diff), from_pt)


def pt1():
    c = get_coord("SHOVEL")
    print(f"Pt1: {c[0]},{c[1]}")

def print_map():
    coord_to_name = {}
    factor = 20
    factored_coord_to_name = {}

    maxx, maxy = 0, 0
    minx, miny = 99999999, 99999999
    ov_cnt = 0
    for name, coord in known.items():
        coord_to_name[coord] = name

        f_c = (coord[0]//factor, coord[1]//factor)
        if f_c in factored_coord_to_name:
            ov_cnt += 1
        factored_coord_to_name[f_c] = name
        # print(f_c)

        maxx = max(maxx, coord[0])
        maxy = max(maxy, coord[1])

        minx = min(minx, coord[0])
        miny = min(miny, coord[1])

    print(f"overlapped due to factoring: {ov_cnt}")
    print(f"x: {minx}-{maxx}, y: {miny}-{maxy}")

    trim_coef = 0

    f_maxx = maxx // factor
    f_minx = minx // factor
    centerx = (f_maxx-f_minx)//2
    f_maxx = f_maxx - int(centerx*trim_coef)
    f_minx = f_minx + int(centerx*trim_coef)

    f_maxy = maxy // factor
    f_miny = miny // factor
    centery = (f_maxy-f_miny)//2
    f_maxy = f_maxy - int(centery*trim_coef)
    f_miny = f_miny + int(centery*trim_coef)
    
    print(f"Factored and trimmed x: {f_minx}-{f_maxx}, y: {f_miny}-{f_maxy}")

    cnt = 0

    for r in range(f_miny, f_maxy+1):
        for c in range(f_minx, f_maxx+1):
            # print((c,r))
            if (c, r) in factored_coord_to_name:
                cnt += 1
                print("#", end="")
            else:
                print(".", end="")
                ...
        print()

    print(f"Factored points plotted {cnt}/{len(factored_coord_to_name)}")


def pt2():
    for name in location_names:
        _=get_coord(name)
        
    print(f"Only {len(known)} locations can be determined")

    print_map()




pt1()
pt2()
