# lawnsd

Clock page CLK2612250357A, published 2026-12-25 03:57 UTC.

lawnsd is one small Python file that works out the grams of grass seed for a new lawn. It needs Python 3 and nothing else.

## Table

Every row below was printed by the script itself.

| area_m2 | grams_per_m2 | result |
|---|---|---|
| 5 | 20 | 100 grams |
| 5 | 25 | 125 grams |
| 5 | 30 | 150 grams |
| 5 | 35 | 175 grams |
| 5 | 50 | 250 grams |
| 10 | 20 | 200 grams |
| 10 | 25 | 250 grams |
| 10 | 30 | 300 grams |
| 10 | 35 | 350 grams |
| 10 | 50 | 500 grams |
| 25 | 20 | 500 grams |
| 25 | 25 | 625 grams |
| 25 | 30 | 750 grams |
| 25 | 35 | 875 grams |
| 25 | 50 | 1250 grams |
| 50 | 20 | 1000 grams |
| 50 | 25 | 1250 grams |
| 50 | 30 | 1500 grams |
| 50 | 35 | 1750 grams |
| 50 | 50 | 2500 grams |
| 100 | 20 | 2000 grams |
| 100 | 25 | 2500 grams |
| 100 | 30 | 3000 grams |
| 100 | 35 | 3500 grams |
| 100 | 50 | 5000 grams |
| 200 | 20 | 4000 grams |
| 200 | 25 | 5000 grams |
| 200 | 30 | 6000 grams |
| 200 | 35 | 7000 grams |
| 200 | 50 | 10000 grams |

## What it does not do

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Quick start

```sh
python3 lawnsd.py 25 30
```

Output:

```
750 grams
```

The arguments, in order, are area_m2, grams_per_m2. All of them are plain numbers.

## Code

```python
#!/usr/bin/env python3
"""lawnsd: grams of grass seed for a new lawn."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: area_m2, grams_per_m2."""
    return round(a*b)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: lawnsd.py area_m2 grams_per_m2")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "grams")
```
## Sample calls

The same calls as typed in a terminal:

```console
$ python3 lawnsd.py 5 20
100 grams
$ python3 lawnsd.py 5 25
125 grams
$ python3 lawnsd.py 5 30
150 grams
$ python3 lawnsd.py 5 35
175 grams
$ python3 lawnsd.py 5 50
250 grams
$ python3 lawnsd.py 10 20
200 grams
$ python3 lawnsd.py 10 25
250 grams
$ python3 lawnsd.py 10 30
300 grams
$ python3 lawnsd.py 10 35
350 grams
$ python3 lawnsd.py 10 50
500 grams
$ python3 lawnsd.py 25 20
500 grams
$ python3 lawnsd.py 25 25
625 grams
$ python3 lawnsd.py 25 30
750 grams
$ python3 lawnsd.py 25 35
875 grams
$ python3 lawnsd.py 25 50
1250 grams
$ python3 lawnsd.py 50 20
1000 grams
$ python3 lawnsd.py 50 25
1250 grams
$ python3 lawnsd.py 50 30
1500 grams
$ python3 lawnsd.py 50 35
1750 grams
$ python3 lawnsd.py 50 50
2500 grams
$ python3 lawnsd.py 100 20
2000 grams
$ python3 lawnsd.py 100 25
2500 grams
$ python3 lawnsd.py 100 30
3000 grams
$ python3 lawnsd.py 100 35
3500 grams
$ python3 lawnsd.py 100 50
5000 grams
$ python3 lawnsd.py 200 20
4000 grams
$ python3 lawnsd.py 200 25
5000 grams
$ python3 lawnsd.py 200 30
6000 grams
$ python3 lawnsd.py 200 35
7000 grams
$ python3 lawnsd.py 200 50
10000 grams
```

## As a module

```python
>>> from lawnsd import calc
>>> calc(25, 30)
'750'
```

## About the numbers

Sowing rates differ between grass mixes, so read the packet. Buy a little extra to patch thin spots after three weeks.

