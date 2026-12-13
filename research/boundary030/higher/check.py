"""Verify the reduction from 119 grouped block types to 30 by 40-cycles."""
from blocksD import DIR, D, canonical, cases, block, graph, require


def find(k):
    faces, marks = block(k)
    vertices = set().union(*map(set, faces))
    require(len(vertices) == 48 and len(marks) == 16, k)
    require(len(set().union(*map(set, marks))) == 32, k)
    g = graph(faces)

    def visit(root, v, seen, length):
        if length == 40:
            return [v] if root in g[v] else None
        for w in g[v]:
            if w > root and not seen >> w & 1:
                path = visit(root, w, seen | (1 << w), length + 1)
                if path:
                    return [v, *path]
        return None

    for root in sorted(vertices):
        cycle = visit(root, root, 1 << root, 1)
        if cycle:
            require(len(set(cycle)) == len(cycle) == 40, cycle)
            require(all(x in g[cycle[i-1]] for i, x in enumerate(cycle)), cycle)
            edges = {frozenset((cycle[i-1], x)) for i, x in enumerate(cycle)}
            require(sum(frozenset(m) in edges for m in marks[:13]) >= 9, cycle)
            return True
    return False


def main():
    source = DIR.parent / "merged/cases.txt"
    all_cases = cases(source)
    survivors = {k for k in all_cases if not find(k)}
    require(survivors == set(D), "D types")
    raw = [row for row in source.read_text().splitlines() if canonical(row) in survivors]
    require(sorted(raw) == sorted((DIR / "remaining.txt").read_text().splitlines()), "raw cases")
    require((len(all_cases), len(D), len(raw)) == (119, 30, 300), "totals")
    print("D types", len(all_cases), "40-cycle cases", len(all_cases)-len(D),
          "remaining", len(D), "raw", len(raw))


if __name__ == "__main__":
    main()
