# OS Lab Programs (Python)

This folder contains standalone Python programs based on the OS lab questions provided.

## Run a program
Open this folder in VS Code, open its terminal, and run (replace the filename as needed):

```powershell
python 02_fcfs_sjf_scheduling.py
```

On some systems use `py filename.py` or `python3 filename.py`.

## Programs
1. `01_system_calls_process_creation.py` — process creation, PID/PPID, file operations, null device and error handling.
2. `02_fcfs_sjf_scheduling.py` — FCFS and non-preemptive SJF.
3. `03_priority_round_robin.py` — non-preemptive priority and Round Robin.
4. `04_scheduling_metrics_threads_ipc.py` — Round Robin metrics/Gantt timeline, threads and Pipe IPC.
5. `05_deadlock_bankers_detection.py` — deadlock conditions, prevention concept, Banker's safety and detection.
6. `06_classical_synchronization.py` — Producer-Consumer, Readers-Writers and Dining Philosophers.
7. `07_race_lock_semaphore.py` — unprotected counter, Lock and Semaphore comparison.
8. `08_thread_creation_models_benefits.py` — single-thread and multithread workload comparison and concepts.
9. `09_paging_segmentation.py` — paging and segmentation address translation.
10. `10_demand_paging_replacement_thrashing.py` — FIFO, LRU and Optimal page replacement.
11. `11_memory_allocation_swapping_address_translation.py` — First/Best/Worst Fit, base-limit translation and simplified swapping.

## Notes
- These are educational simulations, not replacements for real operating-system kernel calls.
- Program 01 uses portable Python process APIs; the device interface is `NUL` on Windows and `/dev/null` on Linux/macOS.
- Scheduling tie-breaks and priority convention are printed or documented in the relevant program.
- The unsafe race-condition example may or may not show a wrong result on every run, especially under CPython's Global Interpreter Lock.
- Run programs individually. No third-party packages are required.
