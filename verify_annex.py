"""Checks ANNEX.txt (or ANEXO.txt) from its text alone.   Usage: python3 verify_annex.py ANNEX.txt   (Python 3, no other file or library)

For each case: the sets, the triangles on every edge, the slacks u, the largest counts, the numbers of red and blue edges, |A|, |B|, r and
the value 2(a+b)+1; then that no case is repeated and that the summary agrees. For the upper bound it checks only that b satisfies the
condition of Table 1 of the article; it does not check the citations or prove the cited theorems."""
import re, sys


def condition(a, b):
    """Condition on b under which a known theorem gives R(B_a,B_b) <= 2(a+b)+1."""
    d = b - a
    if d == 0:                               # a prime p = 3 mod 4 divides 4b+1 exactly once
        n, p = 4 * b + 1, 2
        while n > 1:
            e = 0
            while n % p == 0:
                n, e = n // p, e + 1
            if e == 1 and p % 4 == 3:
                return True
            p += 1
        return False
    if d == 1:
        return True
    if d == 2:
        return b != 6
    if d == 3:
        return all(k * k != b - 1 for k in range(b))
    return d == 4 and b % 2 == 0 and b != 70


def read_case(text):
    """Splits a case into its lines; every line must have exactly the expected form. Raises ValueError otherwise."""
    lines = re.sub(r"\n    (?=[ -]?\d)", " ", text.strip("\n")).split("\n")      # joins the wrapped lines of A, B and u
    title = re.fullmatch(r"(?:CASE|CASO) (\d+)\. R\(B_(\d+), B_(\d+)\) = (\d+)", lines[0])
    if len(lines) != 7 or not title:
        raise ValueError("the case does not have the expected lines")
    sets = []
    for name, line in zip("ABu", (lines[2], lines[3], lines[5])):
        if not re.fullmatch(name + r" =( +\d+)+", line):
            raise ValueError("line %s is not a list of numbers" % name)
        sets.append([int(x) for x in line.split()[2:]])
    return [int(x) for x in title.groups()] + sets + [lines[1], lines[4], lines[6]]


def bound_line(a, b, line):
    """The numbers printed in the upper bound line must be right; names of theorems are not checked."""
    line = re.sub(r" \[.*\]$", "", re.sub(r"^(upper bound|cota superior): ", "", line))
    d = b - a
    if d == 0:
        f = re.match(r"4b\+1 = (\d+) = (\d+) x (\d+), (?:where|y) (\d+) ", line)
        n, p, q, p2 = map(int, f.groups()) if f else (0, 0, 0, 1)
        return n == 4 * b + 1 == p * q and p == p2 and p % 4 == 3 and q % p != 0 and all(p % k for k in range(2, p))
    if d == 1:
        return line in ("R(B_(b-1),B_b) <= 4b-1, no condition", "R(B_(b-1),B_b) <= 4b-1, sin condiciones")
    if d == 2:
        return line in ("b is not 6", "b distinto de 6")
    if d == 3:
        return line in ("b-1 = %d is not a square" % (b - 1), "b-1 = %d no es un cuadrado" % (b - 1))
    return line in ("b even, not 70", "b par, distinto de 70")


def check_case(text):
    """Returns (a, b, number of edges, "ok" or the first thing that is wrong)."""
    try:
        number, a, b, value, A, B, u, head, line, bound = read_case(text)
    except ValueError as error:
        return 0, 0, 0, str(error)
    m = a + b
    n = 2 * m
    if len(set(A)) != len(A) or not all(0 < x < m and (m - x) in A for x in A):
        return a, b, 0, "A is not a symmetric set without 0"
    if len(set(B)) != len(B) or len(B) != a or not all(0 <= x < m for x in B):
        return a, b, 0, "B is not a set of a residues"
    if len(u) != m // 2:
        return a, b, 0, "u does not have floor(m/2) entries"
    red = [set() for _ in range(n)]          # vertices: x_i is i, y_i is m+i
    for i in range(m):
        for x in A:
            red[i].add((i + x) % m)
        for x in range(1, m):
            if x not in A:
                red[m + i].add(m + (i + x) % m)
        for x in B:
            red[i].add(m + (i + x) % m)
            red[m + (i + x) % m].add(i)
    blue = [set(range(n)) - red[v] - {v} for v in range(n)]
    count, most = [0, 0], [0, 0]
    for v in range(n):
        for w in range(v):
            color = 0 if w in red[v] else 1
            pages = len(red[v] & red[w]) if color == 0 else len(blue[v] & blue[w])
            free = (a - 1, b - 1)[color] - pages
            count[color] += 1
            most[color] = max(most[color], pages)
            if free < 0:
                return a, b, sum(count), "forbidden book on edge %d-%d" % (w, v)
            if (v < m) == (w < m):           # same block: compare with the printed slack
                j = (v - w) % m
                if free != u[min(j, m - j) - 1]:
                    return a, b, sum(count), "printed u differs at j=%d" % min(j, m - j)
            elif free != 0:
                return a, b, sum(count), "edge between blocks with slack"
    if value != n + 1 or not condition(a, b):
        return a, b, sum(count), "the value is not justified"
    if head != "a = %d  b = %d  m = %d  N = %d  |A| = %d  |B| = %d  r = 2|A|-m+1 = %d" % (a, b, m, n, len(A), len(B), 2 * len(A) - m + 1):
        return a, b, sum(count), "printed a, b, m, N, |A|, |B| or r differs"
    numbers = (most[0], a - 1, most[1], b - 1, count[0], count[1])
    if line not in ("most: red %d (allowed %d), blue %d (allowed %d); edges: %d red and %d blue" % numbers,
                    "máximo: roja %d (permitido %d), azul %d (permitido %d); aristas: %d rojas y %d azules" % numbers):
        return a, b, sum(count), "printed counts differ"
    if not bound_line(a, b, bound):
        return a, b, sum(count), "the condition printed for the upper bound is wrong"
    return a, b, sum(count), "ok"


def check_text(text, out=lambda s: None):
    """Returns (valid cases, cases, edges, everything agrees)."""
    parts = re.split(r"\n-{50,}\n", text)
    good, total, seen, rows = 0, 0, set(), []
    for k, part in enumerate(parts[1:], 1):
        a, b, edges, result = check_case(part)
        if (a, b) in seen:
            result = "repeated case"
        if not re.match(r"(CASE|CASO) %d\." % k, part):
            result = "wrong case number"
        seen.add((a, b))
        rows.append([k, a, b, a + b, 2 * (a + b), 2 * (a + b) + 1, edges])
        good += result == "ok"
        total += edges
        out("R(B_%d, B_%d) = %d  %6d edges  %s" % (a, b, 2 * (a + b) + 1, edges, result))
    summary = re.split(r"\n(?:SUMMARY|RESUMEN)\n", parts[0])[-1].strip("\n").split("\n")
    printed = [line.split() for line in summary[1:-1]]
    last = ("Total: %d cases, %d edges" % (len(rows), total), "Total: %d casos, %d aristas" % (len(rows), total))
    return good, len(rows), total, good == len(rows) and printed == [[str(x) for x in r] for r in rows] and summary[-1] in last


def main():
    good, cases, total, agrees = check_text(open(sys.argv[1] if len(sys.argv) > 1 else "ANNEX.txt", encoding="utf-8").read(), print)
    print("%d of %d valid, %d edges examined; printed data and summary %s (citations not checked)" % (good, cases, total, "agree" if agrees else "DO NOT AGREE"))
    return 0 if agrees and cases == 36 else 1


if __name__ == "__main__":
    sys.exit(main())
