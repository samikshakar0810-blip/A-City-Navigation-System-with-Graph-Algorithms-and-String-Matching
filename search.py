"""Substring search algorithms for destination names."""


def brute_force_search(names, pattern):
    """Return every name containing pattern, ignoring letter case."""
    pattern = pattern.casefold()
    if not pattern:
        return list(names)
    matches = []
    for name in names:
        text = name.casefold()
        for start in range(len(text) - len(pattern) + 1):
            if text[start:start + len(pattern)] == pattern:
                matches.append(name)
                break
    return matches


def rabin_karp_search(names, pattern):
    """Rabin-Karp substring search with rolling hash and collision verification."""
    if not pattern:
        return list(names)

    pattern = pattern.casefold()
    m = len(pattern)
    base = 256
    modulus = 1_000_000_007
    high_order = pow(base, m - 1, modulus)
    pattern_hash = 0
    for char in pattern:
        pattern_hash = (pattern_hash * base + ord(char)) % modulus

    matches = []
    for name in names:
        text = name.casefold()
        if len(text) < m:
            continue

        window_hash = 0
        for char in text[:m]:
            window_hash = (window_hash * base + ord(char)) % modulus

        found = False
        for start in range(len(text) - m + 1):
            if window_hash == pattern_hash and text[start:start + m] == pattern:
                found = True
                break
            if start < len(text) - m:
                window_hash = (
                    (window_hash - ord(text[start]) * high_order) * base
                    + ord(text[start + m])
                ) % modulus

        if found:
            matches.append(name)
    return matches
