"""Count integer preimages of a conditional affine program."""
import re
from functools import lru_cache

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

def part2(text,target=2026):
    program=parse(text)
    bounds=[None]*(len(program)+1)
    bounds[-1]=(target,target)
    # Calculate conservative feasible envelopes backward.
    for i in range(len(program)-1,-1,-1):
        sign,x,op,y=program[i]
        L,H=bounds[i+1]
        a,b=(L-x,H-x) if sign==1 else (x-H,x-L)
        if op=='<':
            candidates=[(a,min(b,y-1)),(max(L,y),H)]
        elif op=='>':
            candidates=[(max(a,y+1),b),(L,min(H,y))]
        else:
            candidates=[(a,b)]
        candidates=[(a,b) for a,b in candidates if a<=b]
        if not candidates:return 0
        bounds[i]=min(a for a,b in candidates),max(b for a,b in candidates)
    def count(i,L,H):
        lo,hi=bounds[i]
        L,H=max(L,lo),min(H,hi)
        return 0 if L>H else dfs(i,L,H)
    @lru_cache(None)
    def dfs(i,L,H):
        if i==len(program):return 1
        sign,x,op,y=program[i]
        if op=='<':
            a,b=L,min(H,y-1)
            unchanged=count(i+1,max(L,y),H)
        elif op=='>':
            a,b=max(L,y+1),H
            unchanged=count(i+1,L,min(H,y))
        else:
            a,b=L,H
            unchanged=0
        if a>b:return unchanged
        if sign==1:return unchanged+count(i+1,a+x,b+x)
        return unchanged+count(i+1,x-b,x-a)
    return count(0,*bounds[0])

if __name__=='__main__':
    import sys
    from pathlib import Path
    t=Path(sys.argv[1]).read_text() if len(sys.argv)>1 else sys.stdin.read()
    print(part1(t))
    print(part2(t))
