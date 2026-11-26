# Project Report: Integrated OS Resource Manager

## Abstract
The project implements an integrated educational simulator for core operating-system resource-management concepts using Python and a Bash launcher. A shared JSON input drives CPU scheduling, memory allocation, deadlock safety, and disk scheduling. A reporting module consolidates outcomes into machine-readable and human-readable outputs.

## Objectives
1. Demonstrate reusable modular implementation of major OS algorithms.
2. Compare scheduling and disk strategies using common workloads.
3. Validate inputs, handle exceptions, and retain activity logs.
4. Provide reproducible execution, test evidence, and documentation.

## Design and implementation
The CLI is the single entry point. The scheduling module implements FCFS, non-preemptive SJF, and Round Robin. The memory module implements First Fit, Best Fit, and Worst Fit. The deadlock module calculates Need = Maximum − Allocation and repeatedly grants resources to any process whose remaining need is no greater than Work; it returns a safe sequence if all processes can finish. The storage module implements FCFS, SSTF, and SCAN. The reporting module invokes all modules on one dataset and writes a consolidated trace.

## Analysis
CPU scheduling is assessed using average waiting and turnaround time. Memory strategies are compared by whether requests are allocated and the remaining space in selected blocks. Banker's algorithm reports whether the current allocation state is safe. Disk algorithms are compared using total head movement. No single algorithm is universally optimal: SJF can lower mean waiting time but may delay long jobs; Round Robin trades extra switching (not modelled) for fairness; SSTF can favour nearby requests; SCAN bounds directional service more predictably.

## Reliability and testing
The program validates positive memory sizes and time quantum, validates disk range and Banker matrix dimensions, catches common user/data errors in the menu, and writes activity records. Automated tests cover representative success and failure paths. Run `python3 -m unittest discover -s tests -v`.

## Conclusion
The application integrates four major resource-management topics into one reproducible workflow. The modular design, common dataset, consolidated report, Bash launcher, and automated tests make it suitable for a third-year undergraduate OS lab submission. The model is intentionally simplified and is intended for learning rather than production scheduling.
