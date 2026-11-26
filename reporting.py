import json
from pathlib import Path
from .scheduling import fcfs, sjf_non_preemptive, round_robin, summary, Process
from .memory import allocate
from .deadlock import bankers_safety
from .storage import fcfs as disk_fcfs, sstf, scan

def run_demo(data, output_dir):
    out=Path(output_dir); out.mkdir(parents=True,exist_ok=True)
    processes=[Process(**p) for p in data["processes"]]
    sched={}
    for name,fn in [("FCFS",fcfs),("SJF",sjf_non_preemptive),("Round Robin",lambda p:round_robin(p,data.get("quantum",2)))]:
        rows,timeline=fn(processes); sched[name]={"metrics":rows,"summary":summary(rows),"timeline":timeline}
    mem={s:allocate(data["memory_blocks"],data["memory_requests"],s)[0] for s in ("first","best","worst")}
    d=data["deadlock"]; banker=bankers_safety(d["available"],d["allocation"],d["maximum"])
    disk={n:f(data["disk_requests"],data["disk_head"]) for n,f in [("FCFS",disk_fcfs),("SSTF",sstf)]}
    disk["SCAN"]=scan(data["disk_requests"],data["disk_head"],data["disk_size"],data.get("direction","right"))
    result={"scheduling":sched,"memory":mem,"banker":banker,"disk":disk}
    (out/"analysis.json").write_text(json.dumps(result,indent=2))
    lines=["OS RESOURCE MANAGER — DEMO TRACE","="*42,"\nSCHEDULING (average values)"]
    for n,v in sched.items(): lines.append(f'{n:14s} waiting={v["summary"]["average_waiting"]:.2f}  turnaround={v["summary"]["average_turnaround"]:.2f}')
    lines += ["\nMEMORY ALLOCATION"]
    for n,v in mem.items(): lines.append(f"{n.title():8s}: "+", ".join(f'R{x["request"]}->B{x["block"]}' if x["block"] else f'R{x["request"]}->FAIL' for x in v))
    lines += [f'\nBANKER: {"SAFE" if banker["safe"] else "UNSAFE"} '+(" -> ".join(banker["sequence"]) if banker["safe"] else ""), "\nDISK SCHEDULING"]
    for n,v in disk.items(): lines.append(f'{n:8s}: {v["total_head_movement"]} tracks; order={v["order"]}')
    (out/"demo_output.txt").write_text("\n".join(lines)+"\n")
    return result
