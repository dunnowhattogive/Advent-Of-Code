#!/usr/bin/env python3
"""Advent of Code 2026, Day 11, Part 1."""

import re

from pathlib import Path

import sys

LINE=re.compile(r'acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?')

def parse(text):
    out=[]
    for line in text.splitlines():
        if line.strip():
            a,b,op,y=LINE.fullmatch(line.strip()).groups()
            out.append((1 if a is not None else -1,int(a if a is not None else b),op,int(y) if y is not None else None))
    return out

def part1(text,start=2026):
    for sign,x,op,y in parse(text):
        if op is None or op=='<' and start<y or op=='>' and start>y:
            start=sign*start+x
    return start

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(part1(path.read_text(encoding="utf-8")))
