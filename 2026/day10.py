"""Offline Advent of Code 2026 Day 10 solvers."""

from collections import deque
from itertools import product, combinations
from functools import lru_cache
from math import prod
import re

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

def region2(lines):
    edges,robots,shelters=maze(lines)
    dem=[distances(edges,r) for r in robots]
    # The puzzle regions place robots in disjoint connected components.
    # This makes direction transitions independent without allowing collisions.
    if len(set().union(*(d.keys() for d in dem))) != sum(map(len, dem)):
        raise ValueError('Broadcast solver expects one robot per connected component')
    targets=[tuple(shelters & d.keys()) for d in dem]
    reverse=[[[] for _ in edges] for _ in DIRS]
    for i,adj in enumerate(edges):
        for d,j in enumerate(adj):
            reverse[d][j].append(i)
    # Reverse BFS computes exact goal distances for a subset of robots.
    def pattern(group, stop_at=None):
        goals=[p for p in product(*(targets[i] for i in group)) if len(set(p))==len(p)]
        ds=dict.fromkeys(goals,0)
        q=deque(goals)
        while q:
            state=q.popleft()
            if state == stop_at:
                return ds
            cost=ds[state]+1
            for rev in reverse:
                for before in product(*(rev[i] for i in state)):
                    if before not in ds:
                        ds[before]=cost
                        q.append(before)
        return ds

    if len(robots)==2:
        result=pattern((0,1), stop_at=robots).get(robots)
        if result is None:
            raise ValueError("No broadcast solution")
        return result

    single=tuple(pattern((i,)) for i in range(len(robots)))
    patterns=[]
    # Pair abstractions give admissible lower bounds, including synchronization costs.
    for i,j in combinations(range(len(robots)),2):
        if len(dem[i])*len(dem[j])<=50000:
            patterns.append(((i,j),pattern((i,j))))
    # Small four-robot groups tighten the bound for many separated rooms.
    if len(robots)>=3:
        for i in range(0,len(robots),3):
            group=tuple(range(i,min(i+3,len(robots))))
            if len(group)==3 and prod(len(dem[j]) for j in group)<=120000:
                patterns.append((group,pattern(group)))

    @lru_cache(350000)
    def heuristic(state):
        m=max(single[i].get((s,),10**9) for i,s in enumerate(state))
        for group,ds in patterns:
            m=max(m,ds.get(tuple(state[i] for i in group),10**9))
        return m

    # Iterative deepening gives the exact shortest length with modest memory.
    bound=heuristic(robots)
    while bound<10**9:
        seen={}
        def dfs(state,g,h):
            f=g+h
            if f>bound:
                return f
            if h==0 and set(state)<=shelters and len(set(state))==len(state):
                return -1
            if seen.get(state,10**9)<=g:
                return 10**9
            seen[state]=g
            candidates=[]
            for nxt in zip(*(edges[i] for i in state)):
                if nxt!=state and seen.get(nxt,10**9)>g+1:
                    candidates.append((heuristic(nxt),nxt))
            new_bound=10**9
            for nh,nxt in sorted(candidates):
                v=dfs(nxt,g+1,nh)
                if v==-1:
                    return v
                new_bound=min(new_bound,v)
            return new_bound
        result=dfs(robots,0,heuristic(robots))
        if result==-1:
            return bound
        bound=result
    raise ValueError('No broadcast solution')

def day10_part1(text):
    return prod(map(region1,parse(text)))

def day10_part2(text):
    return prod(map(region2,parse(text)))

if __name__=='__main__':
    import sys
    text=open(sys.argv[1]).read()
    solutions=[]
    for lines in parse(text):
        one=region1(lines)
        print('part1 region',one,flush=True)
        two=region2(lines)
        print('part2 region',two,flush=True)
        solutions.append((one,two))
    print(tuple(map(prod,zip(*solutions))))
