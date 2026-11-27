"""Non-preemptive priority and Round Robin scheduling."""
from collections import deque

def get_data():
    n = int(input("Number of processes: "))
    if n <= 0: raise ValueError("Enter at least one process.")
    data, ids = [], set()
    for i in range(n):
        print(f"\nProcess {i+1}")
        pid = input("ID: ").strip()
        at, bt, priority = int(input("Arrival time (>=0): ")), int(input("Burst time (>0): ")), int(input("Priority (integer): "))
        if not pid or pid in ids or at < 0 or bt <= 0: raise ValueError("Invalid/duplicate ID or invalid times.")
        ids.add(pid); data.append({"pid":pid,"at":at,"bt":bt,"priority":priority,"order":i})
    return data

def priority_schedule(data):
    pending, now, slots = data[:], 0, []
    while pending:
        ready = [p for p in pending if p["at"] <= now]
        if not ready:
            nxt = min(p["at"] for p in pending)
            slots.append(("IDLE", now, nxt)); now = nxt
            ready = [p for p in pending if p["at"] <= now]
        # Smaller number means higher priority.
        p = min(ready, key=lambda x:(x["priority"],x["at"],x["order"]))
        slots.append((p["pid"],now,now+p["bt"]))
        now += p["bt"]; pending.remove(p)
    return slots

def round_robin(data, quantum):
    remaining = {p["pid"]:p["bt"] for p in data}
    by_arrival = sorted(data, key=lambda p:(p["at"],p["order"]))
    q, i, now, slots = deque(), 0, 0, []
    while i < len(by_arrival) or q:
        if not q and i < len(by_arrival) and now < by_arrival[i]["at"]:
            slots.append(("IDLE",now,by_arrival[i]["at"]))
            now = by_arrival[i]["at"]
        while i < len(by_arrival) and by_arrival[i]["at"] <= now:
            q.append(by_arrival[i]); i += 1
        if not q: continue
        p = q.popleft()
        run = min(quantum, remaining[p["pid"]])
        slots.append((p["pid"],now,now+run))
        now += run; remaining[p["pid"]] -= run
        while i < len(by_arrival) and by_arrival[i]["at"] <= now:
            q.append(by_arrival[i]); i += 1
        if remaining[p["pid"]] > 0: q.append(p)
    return slots

def main():
    try:
        data = get_data()
        quantum = int(input("\nRound Robin time quantum (>0): "))
        if quantum <= 0: raise ValueError("Time quantum must be positive.")
        print("\nPriority convention: smaller priority number = higher priority.")
        print("Tie-break: earlier arrival, then input order.")
        for title, slots in [("Priority Scheduling",priority_schedule(data)),(f"Round Robin (quantum={quantum})",round_robin(data,quantum))]:
            print(f"\n{title}")
            for pid,start,end in slots: print(f"  {pid}: {start} -> {end}")
            print("Sequence:", " | ".join(s[0] for s in slots))
    except (ValueError, EOFError) as exc: print("Input error:",exc)

if __name__ == "__main__": main()
