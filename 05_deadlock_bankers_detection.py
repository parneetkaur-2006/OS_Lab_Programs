"""Deadlock concepts, safe resource ordering, Banker's safety and detection demo."""
def bankers(allocation, maximum, available):
    n=len(allocation); m=len(available)
    need=[[maximum[i][j]-allocation[i][j] for j in range(m)] for i in range(n)]
    work=available[:]; finish=[False]*n; sequence=[]
    changed=True
    while changed:
        changed=False
        for i in range(n):
            if not finish[i] and all(need[i][j]<=work[j] for j in range(m)):
                work=[work[j]+allocation[i][j] for j in range(m)]
                finish[i]=True; sequence.append(f"P{i}"); changed=True
    return need,sequence,all(finish)

def detection(allocation, request, available):
    work=available[:]; finish=[not any(row) for row in allocation]
    progress=True
    while progress:
        progress=False
        for i,row in enumerate(request):
            if not finish[i] and all(row[j]<=work[j] for j in range(len(work))):
                work=[work[j]+allocation[i][j] for j in range(len(work))]
                finish[i]=True; progress=True
    return [f"P{i}" for i,x in enumerate(finish) if not x]

def main():
    print("=== DEADLOCK HANDLING ===")
    print("Four necessary conditions: mutual exclusion, hold-and-wait, no preemption, circular wait.")
    print("\nControlled circular-wait illustration (logical only; no real blocking):")
    print("P0 holds R1 and requests R2; P1 holds R2 and requests R1 -> circular wait.")
    print("Prevention: impose resource order R1 before R2; processes must request in that order.")
    print("\nEnter Banker's data.")
    try:
        n=int(input("Number of processes: ")); m=int(input("Number of resource types: "))
        if n<=0 or m<=0: raise ValueError("Counts must be positive.")
        print("Allocation matrix:")
        alloc=[[int(x) for x in input(f"P{i}: ").split()] for i in range(n)]
        print("Maximum matrix:")
        maximum=[[int(x) for x in input(f"P{i}: ").split()] for i in range(n)]
        available=[int(x) for x in input("Available vector: ").split()]
        if any(len(r)!=m for r in alloc+maximum) or len(available)!=m: raise ValueError("Matrix/vector width mismatch.")
        if any(x<0 for r in alloc+maximum for x in r) or any(x<0 for x in available): raise ValueError("Values cannot be negative.")
        if any(maximum[i][j]<alloc[i][j] for i in range(n) for j in range(m)): raise ValueError("Maximum must be >= allocation.")
        need,seq,safe=bankers(alloc,maximum,available)
        print("Need matrix:",need)
        print("Safe sequence:", " -> ".join(seq) if safe else "No safe sequence; unsafe state.")
        # Detection input is a current outstanding-request matrix.
        print("\nFor detection, enter outstanding request matrix (same dimensions):")
        request=[[int(x) for x in input(f"P{i}: ").split()] for i in range(n)]
        if any(len(r)!=m or any(x<0 for x in r) for r in request): raise ValueError("Invalid request matrix.")
        deadlocked=detection(alloc,request,available)
        print("Detection result:", "Potentially deadlocked processes: "+", ".join(deadlocked) if deadlocked else "No deadlocked process detected.")
        print("Recovery example: release resources held by a selected process, or terminate that process in a controlled simulation.")
    except (ValueError,EOFError) as exc: print("Input error:",exc)

if __name__=="__main__": main()
