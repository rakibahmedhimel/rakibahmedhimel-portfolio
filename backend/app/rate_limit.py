from collections import defaultdict, deque
from time import time
from fastapi import HTTPException, Request
hits:dict[str,deque]=defaultdict(deque)
def limit(request:Request,scope:str,max_hits:int,window:int):
    key=f"{scope}:{request.client.host if request.client else 'unknown'}";now=time();q=hits[key]
    while q and q[0]<now-window:q.popleft()
    if len(q)>=max_hits:raise HTTPException(429,"Too many requests. Please try again later.")
    q.append(now)
