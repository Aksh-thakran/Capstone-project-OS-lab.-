def fcfs(requests, head):
    order=list(requests); return _result(order,head)

def sstf(requests, head):
    pending=list(requests); order=[]; pos=head
    while pending:
        nxt=min(pending,key=lambda x:(abs(x-pos),x)); order.append(nxt); pending.remove(nxt); pos=nxt
    return _result(order,head)

def scan(requests, head, disk_size, direction="right"):
    if disk_size<=0 or not 0<=head<disk_size: raise ValueError("Invalid disk size or head position")
    if any(not 0<=x<disk_size for x in requests): raise ValueError("Request outside disk range")
    left=sorted(x for x in requests if x<head); right=sorted(x for x in requests if x>=head)
    if direction=="right": order=right+[disk_size-1]+left[::-1]
    elif direction=="left": order=left[::-1]+[0]+right
    else: raise ValueError("Direction must be left or right")
    # Avoid counting a duplicated boundary when no request lies on that side.
    return _result(order,head)

def _result(order,head):
    pos=head; moves=[]
    for x in order: moves.append(abs(x-pos)); pos=x
    return {"order":order,"moves":moves,"total_head_movement":sum(moves)}
