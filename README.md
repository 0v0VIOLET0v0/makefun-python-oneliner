# Prime Sieve in One Line

[![Bounty](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/0v0VIOLET0v0/makefun-python-oneliner/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/0v0VIOLET0v0/makefun-python-oneliner/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the make.fun bounty
[Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
(`u-mfnakmal-best-one-line-of-python-04eb5875`, $2, one paid place).

## What it does

`main.py` (Python 3.13, standard library only) writes a single line of
Python to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt`). The line is a
prime sieve in one list comprehension: it prints every prime from 2 to 99.

```python
print([n for n in range(2,100)if all(n%d for d in range(2,int(n**.5)+1))])
```

The trick is the bound: a number only needs to be tested against divisors
up to its square root, so `all(n%d for d in range(2,int(n**.5)+1))` is both
the whole primality test and the reason the line stays short. It runs
exactly as written and prints the 25 primes below 100:

```
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
```

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py
```
