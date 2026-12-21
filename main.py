#!/usr/bin/env python3
"""Smallest log timing extractor.

Sums every millisecond value that appears between took=
and ms across all stdin log lines; lines without the
field contribute nothing. One regex scan over the whole
input keeps the code tiny, which is the scoring axis.
Decimal values are accepted; a whole total prints as
an integer.
"""

import re
import sys

total = sum(float(v) for v in re.findall(r"took=([\d.]+)ms", sys.stdin.read()))
print(int(total) if total == int(total) else total)
# Revision pass Dec 21: lines without took= still add
# nothing; output unchanged.
