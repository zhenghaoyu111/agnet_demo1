import sys
import itertools


def is_triangle(a, b, c):
    x, y, z = sorted((a, b, c))
    return x + y > z


def can_split_two_triangles(sticks):
    idx = range(6)
    for comb in itertools.combinations(idx, 3):
        first = [sticks[i] for i in comb]
        rest = [sticks[i] for i in idx if i not in comb]
        if is_triangle(*first) and is_triangle(*rest):
            return True
    return False


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    t = int(data[0])
    pos = 1
    out_lines = []
    for _ in range(t):
        if pos + 6 > len(data):
            break
        nums = list(map(int, data[pos:pos + 6]))
        pos += 6
        out_lines.append("Yes" if can_split_two_triangles(nums) else "No")
    sys.stdout.write("\n".join(out_lines))


if __name__ == "__main__":
    main()
