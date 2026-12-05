"""Turn $25 into more in 7 days: one line.

Writes a single concrete, step-by-step money plan to /output/entry.txt.

The plan: spend the whole $25 on a window-cleaning kit, then sell
$20 window cleans door to door from Monday morning. Two houses a day
for six days is $240 by Saturday. If nobody books by noon on day one,
the price drops and the seller moves to the next street.

Stdlib only. The gate needs 1-240 UTF-8 characters, not only whitespace.
"""

import os

LINE = (
    "Spend the $25 on a $10 squeegee, $5 bucket, $3 soap and $7 cloths; "
    "Monday knock on doors offering $20 window cleans per house, "
    "two a day for six days is $240 by Saturday - if nobody books by noon, "
    "cut to $12 and try the next street."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"entry is {len(text)} chars, gate needs 1-240")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"({len(text)} chars)")


if __name__ == "__main__":
    main()
