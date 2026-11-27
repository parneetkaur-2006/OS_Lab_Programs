"""Scheduling metrics + Gantt timelines + Python threads and multiprocessing Pipe."""
from collections import deque
from multiprocessing import Process, Pipe
from threading import Thread, get_ident
from time import perf_counter

def rr_schedule(processes, quantum):
    remaining={p[0]:p[2] for p in processes}
    ordered=sorted(processes,key=lambda p:(p[1],p[3]))
    q=deque(); i=0; now=0; slices=[]; first={}
    while i<len(ordered) or q:
        if not q and i<len(ordered) and now<ordered[i][1]:
            slices.append(("IDLE",now,ordered[i][1])); now=ordered[i][1]
        while i<len(ordered) and ordered[i][1]<=now: q.append(ordered[i]); i+=1
        if not q: continue
        p=q.popleft(); pid,at,bt,_=p
        first.setdefault(pid,now)
        duration=min(quantum,remaining[pid])
        slices.append((pid,now,now+duration)); now+=duration; remaining[pid]-=duration
        while i<len(ordered) and ordered[i][1]<=now: q.append(ordered[i]); i+=1
        if remaining[pid]: q.append(p)
    completion={}
    for pid,_,end in slices:
        if pid!="IDLE" and remaining[pid]==0: completion[pid]=end
    return slices,first,completion

def worker(conn):
    message=conn.recv()
    reply=f"Child process received: {message}"
    conn.send(reply); conn.close()

def main():
    try:
        n=int(input("Number of processes: "))
        if n<=0: raise ValueError("Number must be positive.")
        ps=[]
        for i in range(n):
            pid=input(f"Process {i+1} ID: ").strip()
            at=int(input("Arrival: ")); bt=int(input("Burst: "))
            if not pid or at<0 or bt<=0 or any(x[0]==pid for x in ps): raise ValueError("Invalid process data.")
            ps.append((pid,at,bt,i))
        q=int(input("Round Robin quantum (>0): "))
        if q<=0: raise ValueError("Quantum must be positive.")
        slots,first,ct=rr_schedule(ps,q)
        print("\nGANTT CHART")
        for pid,start,end in slots: print(f"| {pid} [{start}-{end}] ",end="")
        print("|")
        print("\nMETRICS")
        totals=[0,0,0]
        for pid,at,bt,_ in ps:
            turnaround=ct[pid]-at; waiting=turnaround-bt; response=first[pid]-at
            totals[0]+=turnaround; totals[1]+=waiting; totals[2]+=response
            print(f"{pid}: CT={ct[pid]}, TAT={turnaround}, WT={waiting}, RT={response}")
        print("Averages: TAT={:.2f}, WT={:.2f}, RT={:.2f}".format(*(v/n for v in totals)))
    except (ValueError,EOFError) as exc: print("Input error:",exc)

    print("\nTHREAD DEMO")
    def task(label):
        print(f"{label}: thread ID={get_ident()} completed a small task.")
    threads=[Thread(target=task,args=(f"Worker-{i}",)) for i in range(2)]
    for t in threads:t.start()
    for t in threads:t.join()
    print("Threads share process memory; synchronization is needed for shared mutable data.")

    print("\nIPC DEMO (multiprocessing Pipe)")
    parent,child=Pipe()
    proc=Process(target=worker,args=(child,))
    proc.start(); child.close()
    message="Hello from parent process"
    parent.send(message)
    print("Parent sent:",message)
    print("Parent received:",parent.recv())
    proc.join(); parent.close()
    print("Pipe is simple point-to-point IPC; both endpoints must be managed and it is not a broadcast channel.")

if __name__=="__main__": main()
