"""FCFS and non-preemptive SJF; tie-break by arrival time then input order."""
from dataclasses import dataclass

@dataclass
class Process:
    pid: str
    arrival: int
    burst: int
    order: int

def read_processes():
    processes = []
    n = int(input("Number of processes: "))
    if n <= 0:
        raise ValueError("Number of processes must be positive.")
    seen = set()
    for i in range(n):
        print(f"\nProcess {i+1}")
        pid = input("Process ID: ").strip()
        arrival = int(input("Arrival time (>=0): "))
        burst = int(input("Burst time (>0): "))
        if not pid or pid in seen or arrival < 0 or burst <= 0:
            raise ValueError("IDs must be unique/non-empty; arrival >= 0; burst > 0.")
        seen.add(pid)
        processes.append(Process(pid, arrival, burst, i))
    return processes

def schedule_fcfs(data):
    now, result = 0, []
    for p in sorted(data, key=lambda x: (x.arrival, x.order)):
        start = max(now, p.arrival)
        result.append((p.pid, start, start + p.burst, "IDLE" if start > now else None))
        now = start + p.burst
    return result

def schedule_sjf(data):
    remaining = list(data)
    now, result = 0, []
    while remaining:
        ready = [p for p in remaining if p.arrival <= now]
        if not ready:
            next_arrival = min(p.arrival for p in remaining)
            now = next_arrival
            ready = [p for p in remaining if p.arrival <= now]
        p = min(ready, key=lambda x: (x.burst, x.arrival, x.order))
        start = now
        result.append((p.pid, start, start + p.burst, None))
        now += p.burst
        remaining.remove(p)
    return result

def display(title, slots):
    print(f"\n{title}")
    previous_end = 0
    for pid, start, end, _ in slots:
        if start > previous_end:
            print(f"  CPU IDLE: {previous_end} -> {start}")
        print(f"  {pid}: {start} -> {end}")
        previous_end = end
    print("Execution sequence:", " | ".join(x[0] for x in slots))

def main():
    try:
        data = read_processes()
        display("FCFS (arrival order)", schedule_fcfs(data))
        display("Non-preemptive SJF (shortest arrived process)", schedule_sjf(data))
        print("\nTie-break: shorter burst, then earlier arrival, then input order.")
        print("Original input data was preserved and reused for both algorithms.")
    except (ValueError, EOFError) as exc:
        print("Input error:", exc)

if __name__ == "__main__":
    main()
