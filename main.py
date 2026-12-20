"""First-to-Pass Even-Square Sum (make.fun).

Reads the single case file in /input/<id>.in: one line of space-separated
decimal integers (1 to 500,000 of them, each up to 1,000 digits, optional
minus sign). Writes to /output/<id>.out the exact sum of the squares of
the even integers, as one decimal line.

Approach, and why it is exact where a naive port of the brief might not be:

* Parity is read from the last byte of each token. A decimal integer is
  even exactly when its final digit is, so odd tokens -- including
  1,000-digit ones -- are skipped without ever converting them. That is
  both the speed trick (the all-odd and few-even hidden shapes cost
  almost nothing beyond the split) and a correctness guard: no float or
  fixed-width value is ever formed, so nothing rounds at 2**53 or wraps
  at 2**64.
* Even tokens go through Python's arbitrary-precision int() and are
  squared exactly; negative evens square to the same value as their
  positive twins, and 0 contributes 0. The running total is a Python
  int throughout, so a sum with ~2,006 digits prints digit-for-digit.
* Input is read as bytes and split on any whitespace, which accepts the
  specified single-space layout as well as a missing final newline.
  Output is the decimal sum plus one line feed, with no sign, leading
  zero, or separator -- "0" when no token is even.

Local runs may point MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR at scratch
directories; under the grader both default to /input and /output.
"""

import os


def solve(data: bytes) -> bytes:
    """Return the even-square sum of the integers in *data*, as bytes."""
    total = 0
    # split() with no argument also drops any empty fields, so a
    # stray double space in a case file can never reach int().
    for token in data.split():
        # Last byte is the final decimal digit; ASCII '0'..'9' are
        # 48..57, so an even digit is exactly an even byte value.
        if token[-1] & 1 == 0:
            value = int(token)
            # value*value, not value**2: same exact result, and it
            # keeps the hot loop free of the power operator's dispatch.
            total += value * value
    return str(total).encode() + b"\n"


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The grader puts exactly one <id>.in file in the input directory.
    name = next(n for n in os.listdir(input_dir) if n.endswith(".in"))
    with open(os.path.join(input_dir, name), "rb") as fh:
        answer = solve(fh.read())
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, name[:-3] + ".out"), "wb") as fh:
        fh.write(answer)


if __name__ == "__main__":
    main()
