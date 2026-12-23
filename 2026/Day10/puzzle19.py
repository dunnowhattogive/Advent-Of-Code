#!/usr/bin/env python3
"""Advent of Code 2026, Day 10, Part 1."""

from collections import deque

from functools import lru_cache

from math import prod

import re

from pathlib import Path

import sys

DIRS=((0,1),(1,0),(0,-1),(-1,0))

def parse(text):
    return [block.splitlines() for block in re.split(r'\n[ \t]*\n',text.strip('\n'))]

def maze(lines):
    ids={(x,y):i for i,(x,y) in enumerate((x,y) for y,line in enumerate(lines) for x,c in enumerate(line) if c not in '# ')}
    robots=tuple(i for (x,y),i in ids.items() if lines[y][x] == '@')
    shelters=frozenset(i for (x,y),i in ids.items() if lines[y][x]=='S')
    edges=tuple(tuple(ids.get((x+dx,y+dy),i) for dx,dy in DIRS) for (x,y),i in ids.items())
    if not robots or len(shelters)<len(robots):
        raise ValueError(f'Unrecognized map symbols: {set("".join(lines))}')
    return edges,robots,shelters

def distances(edges,s):
    results={s:0}
    q=deque([s])
    while q:
        i=q.popleft()
        for j in edges[i]:
            if j not in results:
                results[j]=results[i]+1
                q.append(j)
    return results

def region1(lines):
    edges,robots,shelters=maze(lines)
    shelters=tuple(shelters)
    dem=[distances(edges,r) for r in robots]
    @lru_cache(None)
    def assign(i,used):
        if i==len(robots):
            return 0
        return min((dem[i][s]+assign(i+1,used|1<<j)
                    for j,s in enumerate(shelters) if not used>>j&1 and s in dem[i]),default=float('inf'))
    d=assign(0,0)
    if d==float('inf'):
        raise ValueError('No shelter assignment')
    return d

def day10_part1(text):
    return prod(map(region1,parse(text)))

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(day10_part1(path.read_text(encoding="utf-8")))
