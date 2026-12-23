#!/usr/bin/env python3
"""Advent of Code 2026, Day 12, Part 1."""

from collections import defaultdict, deque

from heapq import heappop, heappush

import re

from pathlib import Path

import sys

def parse(text):
    rooms = {}
    for block in re.split(r'(?=Room ".)', text.strip()):
        if not block.strip():
            continue
        lines = [line for line in block.splitlines() if line.strip()]
        name = lines[0].split('"')[1]
        n = (len(lines)-1)//2
        rooms[name] = (lines[1:n+1], lines[n+1:])
    return rooms

def mundane(grid):
    n = len(grid)
    ports = []
    for side in range(4):
        for off in range(n):
            pos = ((0,off),(off,n-1),(n-1,off),(off,0))[side]
            if grid[pos[0]][pos[1]] == '.':
                ports.append((side,off,pos))
    edges = []
    for i,(_,_,start) in enumerate(ports):
        dist = {start: 0}
        q = deque([start])
        while q:
            r,c = q.popleft()
            for dr,dc in ((0,1),(0,-1),(1,0),(-1,0)):
                a,b = r+dr,c+dc
                if 0<=a<n and 0<=b<n and grid[a][b]=='.' and (a,b) not in dist:
                    dist[a,b]=dist[r,c]+1
                    q.append((a,b))
        for j,(_,_,end) in enumerate(ports):
            if j>i and end in dist:
                edges.append((i,j,dist[end]))
    return prune([(s,o) for s,o,_ in ports], edges)

def prune(ports, edges):
    used = sorted({i for a,b,_ in edges for i in (a,b)})
    ids = {old:new for new,old in enumerate(used)}
    return [ports[i] for i in used], [(ids[a],ids[b],w) for a,b,w in edges]

def summary(template, old, span):
    n=len(template)
    adj=[]
    cells={}
    boundary=[]
    def connect(a,b,w):
        adj[a].append((b,w))
        adj[b].append((a,w))
    for r,row in enumerate(template):
        for c,ch in enumerate(row):
            ports,edges=old[ch]
            base=len(adj)
            here={}
            cells[r,c]=here
            for i,(side,off) in enumerate(ports):
                node=base+i
                adj.append([])
                here[side,off]=node
                if (side==0 and r==0 or side==1 and c==n-1 or
                    side==2 and r==n-1 or side==3 and c==0):
                    boundary.append(((side,(r if side%2 else c)*span+off),node))
            for a,b,w in edges:
                connect(base+a,base+b,w)
            for (side,off),node in here.items():
                prev=None
                if side==0 and r:
                    prev=cells[r-1,c].get((2,off))
                elif side==3 and c:
                    prev=cells[r,c-1].get((1,off))
                if prev is not None:
                    connect(node,prev,1)
    pairs=[]
    for i,(_,start) in enumerate(boundary):
        targets={node:j for j,(_,node) in enumerate(boundary) if j>i}
        heap=[(0,start)]
        dist={start:0}
        while heap and targets:
            cost,u=heappop(heap)
            if cost!=dist[u]:
                continue
            if u in targets:
                pairs.append((i,targets.pop(u),cost))
            for v,w in adj[u]:
                d=cost+w
                if d<dist.get(v,float('inf')):
                    dist[v]=d
                    heappush(heap,(d,v))
    return prune([p for p,_ in boundary],pairs)

def part1(text, expansions=8):
    rooms=parse(text)
    n=len(rooms['T'][0])
    old={ch:mundane(grid) for ch,(_,grid) in rooms.items()}
    span=n
    # T itself is a recursive deployment, followed by expansions.
    for _ in range(expansions+1):
        old={ch:summary(template,old,span) for ch,(template,_) in rooms.items()}
        span*=n
    ports,edges=old['T']
    return min(d for a,b,d in edges if {ports[a][0],ports[b][0]}=={1,3})

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    print(part1(path.read_text(encoding="utf-8")))
