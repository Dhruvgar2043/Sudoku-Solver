"""Solve an 81-character grid in row order. A dot represents an empty cell."""


class SearchLimit(Exception):
    """The search stopped before it could establish a result."""


def conflicts(grid):
    if len(grid) != 81 or any(c not in ".123456789" for c in grid):
        raise ValueError("Use 81 cells with digits 1–9 or blanks.")
    seen = {}
    duplicates = set()
    for i, digit in enumerate(grid):
        if digit == ".":
            continue
        row, col = divmod(i, 9)
        for key in (("row", row, digit), ("column", col, digit),
                    ("box", row // 3 * 3 + col // 3, digit)):
            if key in seen:
                duplicates.update((i, seen[key]))
            seen[key] = i
    return duplicates


def solve(grid, limit=50000):
    """Return one solution or None. Bound search work per request."""
    if conflicts(grid):
        raise ValueError("Repeated digits")
    # Each placement satisfies four constraints. Each must be met exactly once.
    options = {i: set() for i in range(324)}
    covers = {}
    for i, clue in enumerate(grid):
        row, col = divmod(i, 9)
        box = row // 3 * 3 + col // 3
        for digit in ("123456789" if clue == "." else clue):
            d = int(digit) - 1
            move = (i, digit)
            covers[move] = (i, 81 + row*9 + d, 162 + col*9 + d, 243 + box*9 + d)
            for key in covers[move]:
                options[key].add(move)

    board = list(grid)

    def search():
        nonlocal limit
        if not options:
            return "".join(board)
        if limit <= 0:
            raise SearchLimit
        limit -= 1
        key = min(options, key=lambda k: (len(options[k]), k))
        for move in sorted(options[key]):
            removed = []
            for requirement in covers[move]:
                choices = options.pop(requirement)
                removed.append((requirement, choices))
                for other in choices:
                    for k in covers[other]:
                        if k in options:
                            options[k].remove(other)
            board[move[0]] = move[1]
            answer = search()
            if answer:
                return answer
            # Reverse the removals before trying another candidate.
            for requirement, choices in reversed(removed):
                options[requirement] = choices
                for other in choices:
                    for k in covers[other]:
                        if k in options:
                            options[k].add(other)
        return None

    return search()
