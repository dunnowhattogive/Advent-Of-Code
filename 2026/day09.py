"""Solve a constrained square-grid Hamiltonian pipe cycle by propagation and search."""
from collections import deque
from pathlib import Path
import sys
MASK=dict(zip('|-F7LJ',(5,10,6,12,3,9)))
COST=dict(zip(MASK.values(),(2,3,5,7,11,13)))
DIR=((-1,0),(0,1),(1,0),(0,-1))
def solve(data):
    rows=data.splitlines()
    xy=[(y,x) for y,s in enumerate(rows) for x,c in enumerate(s) if c not in '# ']
    ids={p:i for i,p in enumerate(xy)}
    chars=[rows[y][x] for y,x in xy]
    n=len(xy)
    edges=[]; adj=[[] for _ in xy]; fixed=[]
    for a,(y,x) in enumerate(xy):
        for d,(dy,dx) in enumerate(DIR):
            b=ids.get((y+dy,x+dx))
            need=MASK.get(chars[a],0)&(1<<d)
            if b is None:
                if need: raise ValueError('fixed pipe exits map')
                continue
            if a>b: continue
            rule=[int(bool(MASK[chars[t]]&(1<<k))) for t,k in ((a,d),(b,d^2)) if chars[t] in MASK]
            if rule and len(set(rule))>1:raise ValueError('incompatible pipes')
            e=len(edges); edges.append((a,b))
            adj[a].append((e,d));adj[b].append((e,d^2))
            if rule:fixed.append((e,rule[0]))
    # Each included edge merges components; closing a partial cycle is illegal.
    parent=list(range(n));size=[1]*n; vals=[-1]*len(edges)
    on=[0]*n;unk=list(map(len,adj));trail=[];q=deque(range(n))
    def find(a):
        while parent[a]!=a:a=parent[a]
        return a
    def assign(e,v):
        if vals[e]!=-1:return vals[e]==v
        a,b=edges[e];p=-1;r=-1
        if v:
            p,r=find(a),find(b)
            if p==r:
                if size[p]!=n:return False
                r=-1
            else:
                if size[p]<size[r]:p,r=r,p
                parent[r]=p;size[p]+=size[r]
        on[a]+=v;on[b]+=v;unk[a]-=1;unk[b]-=1;vals[e]=v
        trail.append((e,p,r));q.extend((a,b))
        return True
    def rewind(k):
        q.clear()
        while len(trail)>k:
            e,p,r=trail.pop();v=vals[e];a,b=edges[e];vals[e]=-1
            on[a]-=v;on[b]-=v;unk[a]+=1;unk[b]+=1
            if r!=-1:size[p]-=size[r];parent[r]=r
    for e,v in fixed:
        if not assign(e,v):raise ValueError('premature fixed cycle')
    def dfs():
        # Force neighbors whenever their remaining degree has only one choice.
        while True:
            while q:
                a=q.popleft();need=2-on[a]
                if not 0<=need<=unk[a]:return False
                if unk[a] and (need==0 or need==unk[a]):
                    for e,_ in adj[a]:
                        if vals[e]==-1 and not assign(e,int(bool(need))):return False
            pick=None;score=-100;removed=False
            for e,(a,b) in enumerate(edges):
                if vals[e]!=-1:continue
                p,r=find(a),find(b)
                if p==r and size[p]!=n:
                    assign(e,0);removed=True
                else:
                    s=8*(on[a]+on[b])-unk[a]-unk[b]
                    if s>score:pick=e;score=s
            if not removed:break
        if pick is None:return True
        k=len(trail)
        for v in (1,0):
            if assign(pick,v) and dfs():return True
            rewind(k)
        return False
    sys.setrecursionlimit(max(sys.getrecursionlimit(),len(edges)+100))
    if not dfs():raise ValueError('no Hamiltonian cycle')
    return sum((1+y+1000*x)*COST[sum(1<<d for e,d in adj[v] if vals[e]==1)] for v,(y,x) in enumerate(xy))
if __name__=='__main__':
    print(solve(Path(sys.argv[1]).read_text() if len(sys.argv)>1 else sys.stdin.read()))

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

part2=solve
