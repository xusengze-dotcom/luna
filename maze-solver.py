import sys
from collections import deque

def solve_one(grid):
    # grid: list of strings, # wall, . free, S start, G goal (also accept 0/1)
    R=len(grid); C=len(grid[0]) if R else 0
    s=g=None
    for r,row in enumerate(grid):
        for c,ch in enumerate(row):
            if ch=='S': s=(r,c)
            elif ch in 'GE': g=(r,c)
    if s is None or g is None: return -1
    dist=[[-1]*C for _ in range(R)]
    dq=deque([s]); dist[s[0]][s[1]]=0
    while dq:
        r,c=dq.popleft(); d=dist[r][c]
        if (r,c)==g: return d
        for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nr,nc=r+dr,c+dc
            if 0<=nr<R and 0<=nc<C and dist[nr][nc]<0 and grid[nr][nc] not in '#1':
                dist[nr][nc]=d+1; dq.append((nr,nc))
    return -1

def main():
    data=sys.stdin.read().strip().splitlines()
    if not data: return
    # Format A: first line T, then each maze: R C followed by R rows
    # Format B: single maze rows only
    out=[]
    try:
        t=int(data[0].strip()); idx=1; ok=True
        for _ in range(t):
            if idx>=len(data): ok=False; break
            parts=data[idx].split(); idx+=1
            if len(parts)<2: ok=False; break
            r=int(parts[0]); grid=data[idx:idx+r]; idx+=r
            out.append(str(solve_one(grid)))
        if ok and len(out)==t:
            sys.stdout.write("\n".join(out)); return
    except ValueError:
        pass
    sys.stdout.write(str(solve_one(data)))

if __name__=="__main__":
    main()
