"""Best One Line of Python: print every prime from 2 to 99 in one line.

The entry itself is a single line of Python: a list comprehension over
range(2, 100) that keeps n only when no d in 2..sqrt(n) divides it.
It runs as written, needs only the standard library, and prints the
25 primes below 100. The line itself is 74 characters: every character
earns its place, and the sqrt bound is the trick that makes it fast.
"""

import os

# One line of Python: a prime sieve in a list comprehension.
# Tightened: `)if` needs no space, since `)` already ends the call.
ENTRY = "print([n for n in range(2,100)if all(n%d for d in range(2,int(n**.5)+1))])"


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
