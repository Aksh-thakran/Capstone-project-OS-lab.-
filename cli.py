import argparse, json, logging
from pathlib import Path
from .reporting import run_demo
from .scheduling import Process,fcfs,sjf_non_preemptive,round_robin,summary
from .memory import allocate
from .deadlock import bankers_safety
from .storage import fcfs as disk_fcfs,sstf,scan

logging.basicConfig(filename="activity.log",level=logging.INFO,format="%(asctime)s %(levelname)s %(message)s")
def menu():
    print("\n=== OS Resource Manager ===\n1. Run integrated demo\n2. Process scheduling comparison\n3. Memory allocation\n4. Banker's deadlock safety\n5. Disk scheduling\n0. Exit")
    return input("Select: ").strip()
def main():
    parser=argparse.ArgumentParser(description="Integrated OS resource-management simulator")
    parser.add_argument("--demo",action="store_true",help="run sample dataset without menu")
    parser.add_argument("--input",default="data/sample_input.json")
    parser.add_argument("--output",default="outputs")
    args=parser.parse_args()
    data=json.loads(Path(args.input).read_text())
    if args.demo:
        run_demo(data,args.output); print(Path(args.output,"demo_output.txt").read_text()); logging.info("Integrated demo completed"); return
    while True:
        try:
            choice=menu()
            if choice=="0": print("Goodbye."); break
            if choice=="1": run_demo(data,args.output); print("Demo written to outputs/.")
            elif choice=="2":
                ps=[Process(**p) for p in data["processes"]]
                for name,fn in [("FCFS",fcfs),("SJF",sjf_non_preemptive),("RR",lambda p:round_robin(p,data.get("quantum",2)))]:
                    rows,_=fn(ps); print(name,summary(rows))
            elif choice=="3":
                s=input("Strategy (first/best/worst): ").strip().lower(); print(allocate(data["memory_blocks"],data["memory_requests"],s))
            elif choice=="4":
                d=data["deadlock"]; print(bankers_safety(d["available"],d["allocation"],d["maximum"]))
            elif choice=="5":
                d=data; print("FCFS",disk_fcfs(d["disk_requests"],d["disk_head"])); print("SSTF",sstf(d["disk_requests"],d["disk_head"])); print("SCAN",scan(d["disk_requests"],d["disk_head"],d["disk_size"]))
            else: print("Invalid menu choice. Choose 0–5.")
            logging.info("Menu action %s completed",choice)
        except (ValueError,KeyError,TypeError,json.JSONDecodeError) as exc:
            logging.exception("Input/action error"); print(f"Input error: {exc}")
        except (EOFError,KeyboardInterrupt): print("\nExiting."); break
if __name__=="__main__": main()
