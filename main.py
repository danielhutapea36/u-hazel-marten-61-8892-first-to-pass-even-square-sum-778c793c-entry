"""Sum of the squares of the even integers on one line.

Grader mode (make.fun program/v1 harness): the test line is in
/input/<id>.in (the only file in /input); write the answer to
/output/<id>.out with the same <id>, creating /output if needed.
Standard input is closed and standard output is not read.

Local test mode: if /input does not exist, read the file named by
argv[1] if given, otherwise standard input, and print the answer.
This lets the public examples be checked directly.

Rules handled:
  * an integer is even when it divides by 2 exactly; 0 and negative
    evens count (-2 adds 4, 0 adds 0); odd integers are ignored.
  * no even integer on the line -> answer 0.
  * integers may be up to 1,000 digits, so Python's exact integers
    are used throughout; no floats, no fixed-width arithmetic.
  * output is the decimal sum followed by a line feed; never
    negative, no sign, no leading zero.
"""

import os
import sys

# The answer has at most ~2,006 digits, inside Python's default
# 4,300-digit limit, but raise the cap defensively so a much larger
# input can never trip the int<->str conversion guard.
try:
    sys.set_int_max_str_digits(100000)
except AttributeError:  # pragma: no cover - Python < 3.11
    pass


def even_square_sum(data: bytes) -> int:
    """Sum of x*x for every even integer token in *data*.

    Evenness of a decimal integer depends only on its last digit,
    so odd tokens are skipped without converting them to int at
    all. That matters for the all-odd test (250,000 tokens, 1,000
    of them 100-1,000 digits) and the mixed-size test: only even
    tokens pay for a big-int conversion, and every token is still
    examined exactly once.
    """
    total = 0
    for token in data.split():
        if token[-1] & 1 == 0:  # last digit '0','2','4','6','8'
            value = int(token)
            total += value * value
    return total


def main() -> int:
    input_dir = "/input"
    if os.path.isdir(input_dir):
        names = [name for name in os.listdir(input_dir)
                 if name.endswith(".in")]
        if not names:
            return 1
        names.sort()
        in_name = names[0]
        case_id = in_name[:-3]
        with open(os.path.join(input_dir, in_name), "rb") as fh:
            data = fh.read()
        total = even_square_sum(data)
        os.makedirs("/output", exist_ok=True)
        out_path = os.path.join("/output", case_id + ".out")
        with open(out_path, "wb") as fh:
            fh.write(str(total).encode("ascii") + b"\n")
        return 0

    # Local test mode.
    if len(sys.argv) > 1:
        with open(sys.argv[1], "rb") as fh:
            data = fh.read()
    else:
        data = sys.stdin.buffer.read()
    sys.stdout.write(str(even_square_sum(data)) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
