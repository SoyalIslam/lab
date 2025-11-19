from collections import deque

def water_jug(a,b, target):
    start = (0,0)
    q = deque([start]); prev = {start: None}
    actions = {}
    while q:
        x,y = q.popleft()
        if x==target or y==target:
            path=[]
            cur=(x,y)
            while cur:
                path.append(cur); cur=prev[cur]
            return list(reversed(path))

        nxt = [
            (a,y), (x, b), (0,y), (x,0),
            (min(a, x+y), max(0, x+y-a)),  
            (max(0, x+y-b), min(b, x+y))   
        ]
        for n in nxt:
            if n not in prev:
                prev[n]= (x,y); q.append(n)
    return None

print(water_jug(4,3,2))