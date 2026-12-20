# First-to-Pass Even-Square Sum — entry

Bounty: "First-to-Pass Even-Square Sum"
(slug `u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c`,
$2, free entry, deadline 24 Dec 2026 09:00 WIB). First-to-pass
scoring: the entry must pass every hidden test; ties go to the
earlier entry.

## Task

Read one line of integers and write the sum of the squares of its
even integers.

## Approach

`main.py` (Python 3, stdlib only):

- **Grader mode:** discovers the single `.in` file in `/input`,
  derives the case id, reads the line as bytes, and writes the
  decimal answer plus LF to `/output/<id>.out` (creating `/output`
  if needed). Standard input is closed and standard output is not
  read, so the program never touches either in this mode.
- **Local test mode:** if `/input` does not exist, reads the file
  named by `argv[1]` (or stdin) and prints the answer, so the
  public examples can be checked directly.
- **Parsing:** `data.split()` on any whitespace (also tolerates a
  missing final LF). Tokens are converted with Python's exact
  `int()` — no floats, no fixed-width arithmetic — so integers of
  up to 1,000 digits and answers of ~2,006 digits are exact.
- **Parity shortcut (improvement pass):** evenness of a decimal
  integer depends only on its last digit, so the program checks
  the token's last byte (`token[-1] & 1 == 0`) and only converts
  even tokens to int. Odd tokens — including 1,000-digit odds in
  the all-odd hidden test — never pay for a big-int conversion.
- **Digit cap:** `sys.set_int_max_str_digits(100000)` is set
  defensively; the answer is at most ~2,006 digits, inside the
  default 4,300 limit anyway.
- **Memory:** tokens are processed one at a time from the split
  list; no list of parsed integers is kept. The line is at most
  5 MB, well within the 1024 MB limit.

## Edge cases handled

- 0 and negative evens count: `-2` adds 4, `0` adds 0.
- Negative odds are ignored (Python's `% 2` and the last-digit
  check both agree: `-3` is odd).
- No even integer on the line -> answer `0` (never an empty line).
- Integers up to 1,000 digits, including a single 1,000-digit
  negative even; answer exact, no leading zero, no sign, no
  decimal point or exponent.
- Missing final LF accepted; exactly-one-space separators assumed
  but any whitespace split works.
- Output is deterministic: same input always produces the same
  bytes (verified by running twice).

## Test results

Public examples (byte-exact vs `examples/reference/`): all 4 PASS
— ex1-brief (20), ex2-brief (0), ex3-brief (104), p1-practice
(18 integers incl. 64-bit edges and 60–150 digit integers).

Grader file-I/O mode: `/input/f01.in` = `1 2 3 4` produced
`/output/f01.out` = `20\n`, exit 0.

Stress tests (local mode, Python 3 on this VM, startup included):

| Test | Result | Time |
| --- | --- | --- |
| 500,000 small ints (-999,999..999,999) | PASS | 0.16 s |
| Single 1,000-digit negative even | PASS | 0.05 s |
| All-odd line, 250,000 ints | PASS (0) | 0.06 s |
| `-7 0 5` | PASS (0) | 0.03 s |
| Negatives only, 250,000 ints (1–10 digits) | PASS | 0.09 s |
| 4,000 ints of 100–1,000 digits | PASS | 0.07 s |
| Missing final LF (`1 2 3 4`) | PASS (20) | 0.05 s |
| Determinism (same input run twice) | PASS | — |

All timings are far inside the 5 s (large) / 2 s (small) limits,
leaving ample headroom for a slower grader machine.

## Commits

1. v1: even-square sum, file I/O via `/input` + `/output`, local
   test mode.
2. Improvement: last-digit parity check (skip int() for odd
   tokens) + this README.
