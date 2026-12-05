from typing import Callable


def _oct(val: str) -> str:
    return oct(int(val))[2:]

def _bksp(val: str) -> str:
    if len(val) == 1:
        return "0"
    return val[:len(val)-1]

def _make_change_f(_from: str, _to: str):
    def _change(val: str) -> str:
        return val.replace(_from, _to)
    return _change

def _make_div_f(den: str):
    def _divide(val: str) -> str:
        return str(int(val)//int(den))
    return _divide

def _make_mul_f(m: str):
    def _multiply(val: str) -> str:
        return str(int(val) * int(m))
    return _multiply

def _make_append_f(d: str):
    def _append(val: str) -> str:
        if val == "0":
            return d
        return val + d
    return _append

def parse_operator(s: str) -> Callable:
    inner = s.strip("[]")
    if inner == "oct":
        return _oct
    if inner == "bksp":
        return _bksp
    if "->" in inner:
        return _make_change_f(inner[0], inner[-1])
    if "/" in inner:
        return _make_div_f(inner[1])
    if "*" in inner:
        return _make_mul_f(inner[1])
    if inner.isdigit():
        return _make_append_f(inner)

    raise ValueError("can't parse: "+s)


with open("./data.txt", "r") as f:
    operators = [parse_operator(s) for s in f.read().strip().split(" ")]


def pt1():
    seen = set("0")
    for o1 in operators:
        for o2 in operators:
            for o3 in operators:
                seen.add(o1(o2(o3("0"))))
    print(sum(map(int, seen)))

def pt2():
    q: list[str] = ["0"]
    seen = set()

    while q:
        el = q.pop()
        if el in seen:
            continue

        if len(el) > 4:
            continue

        seen.add(el)

        for op in operators:
            nxt = op(el)
            q.append(nxt)

    print(sum(map(int, seen)))


pt1()
pt2()
