from dataclasses import dataclass
from collections import deque

@dataclass
class Process:
    pid: str
    arrival: int
    burst: int
    priority: int = 0


def _metrics(processes, completion):
    rows=[]
    for p in processes:
        tat=completion[p.pid]-p.arrival
        waiting=tat-p.burst
        rows.append({"pid":p.pid,"arrival":p.arrival,"burst":p.burst,
                     "completion":completion[p.pid],"turnaround":tat,"waiting":waiting})
    return rows


def fcfs(processes):
    ps=sorted(processes,key=lambda p:(p.arrival,p.pid)); t=0; comp={}; timeline=[]
    for p in ps:
        if t<p.arrival: timeline.append(("IDLE",t,p.arrival)); t=p.arrival
        start=t; t+=p.burst; comp[p.pid]=t; timeline.append((p.pid,start,t))
    return _metrics(processes,comp),timeline


def sjf_non_preemptive(processes):
    pending=list(processes); t=0; comp={}; timeline=[]
    while pending:
        ready=[p for p in pending if p.arrival<=t]
        if not ready:
            nxt=min(p.arrival for p in pending); timeline.append(("IDLE",t,nxt)); t=nxt; continue
        p=min(ready,key=lambda x:(x.burst,x.arrival,x.pid)); pending.remove(p)
        start=t; t+=p.burst; comp[p.pid]=t; timeline.append((p.pid,start,t))
    return _metrics(processes,comp),timeline


def round_robin(processes, quantum=2):
    if quantum<=0: raise ValueError("Time quantum must be positive")
    ps=sorted(processes,key=lambda p:(p.arrival,p.pid)); rem={p.pid:p.burst for p in ps}
    t=0; i=0; q=deque(); comp={}; timeline=[]
    while i<len(ps) or q:
        if not q and i<len(ps) and t<ps[i].arrival:
            timeline.append(("IDLE",t,ps[i].arrival)); t=ps[i].arrival
        while i<len(ps) and ps[i].arrival<=t: q.append(ps[i]); i+=1
        p=q.popleft(); run=min(quantum,rem[p.pid]); start=t; t+=run; rem[p.pid]-=run
        timeline.append((p.pid,start,t))
        while i<len(ps) and ps[i].arrival<=t: q.append(ps[i]); i+=1
        if rem[p.pid]: q.append(p)
        else: comp[p.pid]=t
    return _metrics(processes,comp),timeline


def summary(rows):
    n=len(rows)
    return {"average_waiting":sum(r["waiting"] for r in rows)/n if n else 0,
            "average_turnaround":sum(r["turnaround"] for r in rows)/n if n else 0}
