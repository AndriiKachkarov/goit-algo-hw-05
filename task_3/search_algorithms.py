# --- Boyer-Moore Helper Functions ---

def z_algorithm(pattern: str) -> list[int]:
    """
    Computes the Z-array for the pattern.
    Z[i] is the length of the longest substring starting at pattern[i]
    that is also a prefix of the pattern.
    Used for the Good Suffix Heuristic.
    """
    m = len(pattern)
    z = [0] * m
    l, r = 0, 0
    for i in range(1, m):
        if i <= r:
            z[i] = min(r - i + 1, z[i - l])
        while i + z[i] < m and pattern[z[i]] == pattern[i + z[i]]:
            z[i] += 1
        if i + z[i] - 1 > r:
            l, r = i, i + z[i] - 1
    return z


def build_good_suffix_shifts(pattern: str) -> list[int]:
    """
    Precomputes the shift array for the Good Suffix Heuristic (GSH).
    This array is used to determine the shift when a matched suffix
    can be found elsewhere in the pattern or when a pattern border
    matches the suffix.
    """
    m = len(pattern)
    # 1. Compute Z-array for the reversed pattern
    # The reversed Z-array helps find the longest proper suffix of P that
    # is also a prefix of P (the border shift).
    reversed_z = z_algorithm(pattern[::-1])[::-1]

    # 2. Initialize the shift table: default shift is m (full pattern length)
    # shift[i] is the shift distance if mismatch occurs at pattern[i-1]
    suffix_shift = [m] * (m + 1)

    # 3. Case 2: Border shift (Longest prefix of P that is a suffix of the matched part)
    for i in range(m):
        # reversed_z[i] is the length of the longest suffix of P[:i+1] that is also a prefix of P.
        rz = reversed_z[i]

        # If rz is i+1, it means pattern[:i+1] is a border.
        # This handles shifts when the matched suffix is not found elsewhere,
        # but a border of the pattern matches the prefix of the matched suffix.
        if rz == i + 1:
            for j in range(m - rz):
                # Apply the shift m - rz to all positions before the start of the border.
                if suffix_shift[j] == m:
                    suffix_shift[j] = m - rz

    # 4. Case 1: Match shift (Next occurrence of the matched suffix)
    # Z-algorithm on the normal pattern helps identify internal matches.
    z = z_algorithm(pattern)
    for i in range(m - 1):
        # z[i] is the length of the longest prefix of P that starts at P[i].
        # If z[i] > 0, it means P[i : i + z[i]] matches P[:z[i]].
        # j is the start of the matching suffix in the pattern.
        j = m - z[i]

        # If the shift hasn't been set by a border shift (or is still the default m),
        # set it based on the internal match.
        if z[i] > 0 and suffix_shift[j] == m:
            # Shift = start_of_match - start_of_prefix
            suffix_shift[j] = m - 1 - i

    return suffix_shift


def build_bad_char_shifts(pattern: str) -> dict:
    """
    Computes the Bad Character shift table (Rabin-Karp style pre-processing).
    Stores the index of the last occurrence of each character in the pattern.
    """
    table = {}
    m = len(pattern)
    # For each character in the pattern (excluding the last one)
    for i in range(m - 1):
        table[pattern[i]] = i
    return table


def boyer_moore_search(text: str, pattern: str) -> int:
    """
    Full Boyer-Moore algorithm for substring search combining
    the Bad Character Heuristic (BCH) and the Good Suffix Heuristic (GSH).
    """
    n = len(text)
    m = len(pattern)
    if m == 0:
        return 0
    if n < m:
        return -1

    # 1. Pre-processing: Build shift tables
    bad_char_shifts = build_bad_char_shifts(pattern)
    good_suffix_shifts = build_good_suffix_shifts(pattern)

    i = 0  # Starting index of the pattern in the text (the window)

    # Iterate through the text
    while i <= n - m:
        j = m - 1  # Start comparing from the end of the pattern

        # Keep matching characters from right to left
        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1

        # Found a match (j < 0)
        if j < 0:
            return i # Pattern found at index i

        # Mismatch occurred at pattern index j

        # A. Bad Character Heuristic (BCH)
        mismatched_char = text[i + j]
        # last_occurrence is the index of the last time this char appeared in P before index j
        last_occurrence = bad_char_shifts.get(mismatched_char, -1)

        # BCH shift: max(1, mismatch_position (j) - last_occurrence_index)
        bch_shift = max(1, j - last_occurrence)

        # B. Good Suffix Heuristic (GSH)
        # good_suffix_shifts[j + 1] gives the optimal shift for a mismatch at pattern[j]
        gsh_shift = good_suffix_shifts[j + 1]

        # C. Combined Shift: Take the maximum of the two heuristics
        i += max(bch_shift, gsh_shift)

    return -1


def compute_lps(pattern):
    """Compute the Longest Prefix Suffix (LPS) array for KMP algorithm."""
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps

def kmp_search(main_string, pattern):
    """
    Knuth-Morris-Pratt (KMP) algorithm for substring search.
    Finds the first occurrence of the pattern in the text.
    """
    m = len(pattern)
    n = len(main_string)

    lps = compute_lps(pattern)

    i = j = 0

    while i < n:
        if pattern[j] == main_string[i]:
            i += 1
            j += 1
        elif j != 0:
            j = lps[j - 1]
        else:
            i += 1

        if j == m:
            return i - j

    return -1


def polynomial_hash(s, base=256, modulus=101):
    """
    Computes the polynomial rolling hash of a string.
    """
    n = len(s)
    hash_value = 0
    for i, char in enumerate(s):
        power_of_base = pow(base, n - i - 1) % modulus
        hash_value = (hash_value + ord(char) * power_of_base) % modulus
    return hash_value

def rabin_karp_search(main_string, substring):
    """
    Rabin-Karp algorithm for substring search.
    Finds the first occurrence of the substring in the main string.
    """

    substring_length = len(substring)
    main_string_length = len(main_string)

    base = 256
    modulus = 101

    substring_hash = polynomial_hash(substring, base, modulus)
    current_slice_hash = polynomial_hash(main_string[:substring_length], base, modulus)

    h_multiplier = pow(base, substring_length - 1) % modulus

    for i in range(main_string_length - substring_length + 1):
        if substring_hash == current_slice_hash:
            if main_string[i:i+substring_length] == substring:
                return i

        if i < main_string_length - substring_length:
            current_slice_hash = (current_slice_hash - ord(main_string[i]) * h_multiplier) % modulus
            current_slice_hash = (current_slice_hash * base + ord(main_string[i + substring_length])) % modulus
            if current_slice_hash < 0:
                current_slice_hash += modulus

    return -1