"""Reconstruct a normalized binary word promised to have at most three runs."""


def largest_true(low, high, test):
    """The unknown threshold is in [low, high]; test(i) means threshold >= i."""
    while low < high:
        middle = (low + high + 1) // 2
        if test(middle):
            low = middle
        else:
            high = middle - 1
    return low


def reconstruct(n, query):
    """Read positive prefix periods through query(i), a function returning a collection."""
    if n < 2:
        return "0" * n
    final = query(n)
    if 1 in final:
        return "0" * n

    def constant_prefix(i):
        return 1 in query(i)

    if n - 1 not in final:
        a = largest_true(1, n - 1, constant_prefix)
        return "0" * a + "1" * (n - a)

    # Three runs. The longest proper border is min(first run, last run).
    border = n - min(final)
    upper = n - border - 1
    if upper == border:
        a = c = border
    elif constant_prefix(border + 1):
        c = border
        a = largest_true(border + 1, upper, constant_prefix)
    else:
        a = border

        def ends_in_zeros(count):
            i = n - count + 1
            return i - 1 in query(i)

        c = largest_true(border, upper, ends_in_zeros)
    return "0" * a + "1" * (n - a - c) + "0" * c
