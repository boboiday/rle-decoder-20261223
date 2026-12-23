"""Fast run-length decoder.

The judge places one ``<id>.in`` file in ``/input`` and expects the
decoded text in ``/output/<id>.out``.  The input is a single line of
pairs: a lowercase letter followed by a positive decimal count, for
example ``a3b1c12`` decodes to ``aaabcccccccccccc``.

Two paths keep CPU time low at both ends of the size range:

* Small inputs use a plain byte loop and skip building any lookup
  tables, so tiny tests pay almost no startup cost.
* Large inputs extract all letters and all count chunks with two
  C-level ``bytes.translate`` passes, resolve counts through a caching
  dict, and reuse prebuilt run strings for the common small counts.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"

# Inputs shorter than this are cheaper to decode with a simple loop
# than to set up the lookup tables used by the large path.
SMALL_LIMIT = 4096

# Runs up to this length are prebuilt for every letter.
PREBUILT_MAX = 64


class CountCache(dict):
    """Dict mapping count byte strings to ints, parsing on first sight.

    Most counts repeat, so caching turns the common case into a plain
    dict lookup.  Counts 1..99 are prefilled by the caller because
    they dominate typical inputs.
    """

    def __missing__(self, key):
        value = int(key)
        self[key] = value
        return value


def decode_small(data):
    """Decode a short input with a straightforward byte loop."""
    runs = []
    append = runs.append
    index = 0
    length = len(data)
    while index < length:
        letter = data[index]
        if letter == 10:  # trailing LF ends the single input line
            break
        index += 1
        start = index
        while index < length and 48 <= data[index] <= 57:
            index += 1
        append(bytes((letter,)) * int(data[start:index]))
    return b"".join(runs)


def decode_large(data):
    """Decode a large input with translate passes and cached runs."""
    # Count lookup: prefill 1..99, parse and cache anything larger.
    count_cache = CountCache(
        {str(number).encode(): number for number in range(1, 100)}
    )

    # Prebuilt runs indexed by letter byte value; slots below 'a'
    # stay None because they are never looked up.
    run_table = [None] * 97 + [
        [bytes((letter,)) * count for count in range(PREBUILT_MAX + 1)]
        for letter in range(97, 123)
    ]
    # Single-letter bytes for counts beyond the prebuilt range.
    singles = [b""] * 97 + [bytes((letter,)) for letter in range(97, 123)]

    # Letters are what remains after deleting digits and the LF.
    letters = data.translate(None, b"0123456789\n")

    # Counts are what remains after blanking the letters; splitting
    # on the resulting spaces yields each count chunk in order.
    space_table = bytes.maketrans(
        b"abcdefghijklmnopqrstuvwxyz", b" " * 26
    )
    counts = list(map(count_cache.__getitem__, data.translate(space_table).split()))

    runs = [
        run_table[letter][count]
        if count <= PREBUILT_MAX
        else singles[letter] * count
        for letter, count in zip(letters, counts)
    ]
    return b"".join(runs)


def main():
    # The judge supplies exactly one input file; its stem (which may
    # itself contain dots) names the output file, so only the final
    # ".in" suffix is stripped below.
    name = os.listdir(INPUT_DIR)[0]
    stem = name[:-3] if name.endswith(".in") else name

    with open(INPUT_DIR + "/" + name, "rb") as handle:
        data = handle.read()

    if len(data) < SMALL_LIMIT:
        decoded = decode_small(data)
    else:
        decoded = decode_large(data)

    # Two writes avoid copying the (possibly megabyte-sized) result
    # just to append the single trailing LF.
    with open(OUTPUT_DIR + "/" + stem + ".out", "wb") as handle:
        handle.write(decoded)
        handle.write(b"\n")


if __name__ == "__main__":
    main()
