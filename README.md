# OS Resource Manager

**Integrated Python + Bash Operating-System Resource Management Simulator**  
Third-year B.Tech CSE project | Version 1.0.0

## 1. Overview
This command-line application demonstrates four connected OS resource-management areas: CPU process scheduling, contiguous memory allocation, deadlock avoidance using the Banker's safety algorithm, and disk scheduling. A single JSON dataset feeds the modules; the reporting layer combines their results into one analysis file and readable trace. Bash provides a reproducible launcher.

## 2. Architecture

```text
run.sh (Bash entry point)
  └── os_sim.cli (interactive menu / --demo)
       ├── scheduling.py  → FCFS, non-preemptive SJF, Round Robin
       ├── memory.py      → First Fit, Best Fit, Worst Fit
       ├── deadlock.py    → Banker's safety test
       ├── storage.py     → FCFS, SSTF, SCAN
       └── reporting.py   → integrated JSON + text report
              ↑
       data/sample_input.json
```

## 3. Requirements
- Python 3.9 or newer
- Bash (Linux/macOS; on Windows use WSL or Git Bash)
- No third-party Python packages required for the simulator or tests

## 4. Run
```bash
chmod +x run.sh
./run.sh                 # interactive menu
./run.sh --demo          # run all modules against sample data
python3 -m unittest discover -s tests -v
```
The demo writes `outputs/analysis.json` and `outputs/demo_output.txt`. Activity is appended to `activity.log` when the interactive CLI runs.

## 5. Input format
Edit `data/sample_input.json`. It contains process arrival/burst times, Round Robin quantum, memory block/request sizes, Banker's available/allocation/maximum matrices, and disk request/head/disk-size values. Sizes and burst times must be positive; disk tracks must lie in `[0, disk_size)`.

## 6. Algorithms and measures
| Area | Algorithms | Main output |
|---|---|---|
| CPU | FCFS, SJF (non-preemptive), Round Robin | Completion, waiting and turnaround time; averages |
| Memory | First Fit, Best Fit, Worst Fit | Block assignment and internal leftover per allocated block |
| Deadlock | Banker's safety algorithm | Safe/unsafe state and safe sequence |
| Disk | FCFS, SSTF, SCAN | Service order and total head movement |

Waiting time = turnaround time − CPU burst. Turnaround time = completion time − arrival time. Disk movement is the sum of absolute track-to-track distances. The SCAN implementation includes travel to the relevant disk boundary before reversing.

## 7. Sample observations
On the supplied workload, the report compares average CPU waiting/turnaround time and disk head movement. Algorithm performance is workload-dependent: SJF favours short jobs, Round Robin improves time-sharing responsiveness, SSTF reduces local seek distance but may starve distant requests, and SCAN provides more systematic directional service. Memory fit results depend on request order and block sizes. The Banker's example is expected to be safe.

## 8. Testing
Seven unit tests cover FCFS metrics, invalid Round Robin quantum, best-fit selection, invalid memory size, Banker's safety, SSTF movement, and invalid disk-head boundary. Run the test command above.

## 9. Limitations / future scope
This is an educational simulator, not a kernel-level implementation. It models contiguous allocation and simplified disk geometry; it does not model context-switch overhead, paging/TLBs, I/O concurrency, or real device latency. Future work can add preemptive priority scheduling, page replacement, resource-request simulation, and a GUI.

## 10. Repository structure
`os_sim/` source modules; `data/` sample JSON; `tests/` automated tests; `outputs/` generated traces; `screenshots/` terminal evidence; `run.sh` Bash integration.
