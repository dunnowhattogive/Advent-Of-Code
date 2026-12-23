#!/usr/bin/env python3
"""Advent of Code 2026, Day 9, Part 1."""

from pathlib import Path

import sys

MASK=dict(zip('|-F7LJ',(5,10,6,12,3,9)))

COST=dict(zip(MASK.values(),(2,3,5,7,11,13)))

DIR=((-1,0),(0,1),(1,0),(0,-1))

def part1(data):
    """Propagate only local edge constraints, not the global cycle condition."""
    rows=data.strip().splitlines()
    h,w=len(rows),len(rows[0])
    domains=[[{0} if c=='#' else set(MASK.values()) if c=='.' else {MASK[c]} for c in row] for row in rows]
    change=True
    while change:
        change=False
        for y in range(h):
            for x in range(w):
                old=domains[y][x]
                new=set()
                for mask in old:
                    valid=True
                    for d,(dy,dx) in enumerate(DIR):
                        a,b=y+dy,x+dx
                        bit=bool(mask&(1<<d))
                        if not (0<=a<h and 0<=b<w):
                            valid=not bit
                        else:
                            valid=any(bool(m&(1<<(d^2)))==bit for m in domains[a][b])
                        if not valid:
                            break
                    if valid:
                        new.add(mask)
                if not new:
                    raise ValueError('incompatible pipes')
                if new!=old:
                    domains[y][x]=new
                    change=True
    return sum((1+y+1000*x)*COST.get(next(iter(d)),0) for y,row in enumerate(domains) for x,d in enumerate(row) if len(d)==1)

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(part1(path.read_text(encoding="utf-8")))
