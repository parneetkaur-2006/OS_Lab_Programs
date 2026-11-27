"""FIFO, LRU and Optimal page replacement with per-reference frame trace."""
def simulate(refs, capacity, method):
    frames=[]; last_used={}; faults=hits=0; trace=[]
    for index,page in enumerate(refs):
        if page in frames:
            hits+=1; status="HIT"
        else:
            faults+=1; status="FAULT"
            if len(frames)<capacity: frames.append(page)
            else:
                if method=="FIFO": victim=frames.pop(0)
                elif method=="LRU":
                    victim=min(frames,key=lambda x:last_used[x]); frames.remove(victim)
                else:
                    future=refs[index+1:]
                    victim=max(frames,key=lambda x:future.index(x) if x in future else float("inf"))
                    frames.remove(victim)
                frames.append(page)
        last_used[page]=index
        trace.append((page,frames[:],status))
    return hits,faults,trace

def main():
    try:
        refs=[int(x) for x in input("Reference string (space-separated pages): ").split()]
        count=int(input("Frame count (>0): "))
        if not refs or count<=0: raise ValueError("Reference string must be non-empty and frame count positive.")
        for method in ("FIFO","LRU","OPTIMAL"):
            hits,faults,trace=simulate(refs,count,method)
            print(f"\n{method}")
            for page,frames,status in trace:print(f"Page {page:>3}: frames={frames} -> {status}")
            total=hits+faults
            print(f"Hits={hits}; Faults={faults}; Hit ratio={hits/total:.2%}; Fault ratio={faults/total:.2%}")
        print("\nThrashing illustration: a workload with a very high page-fault rate relative to its references may indicate insufficient frames; this simplified simulation is not a full OS thrashing detector.")
        print("Try the same reference string with different frame counts to compare.")
    except (ValueError,EOFError) as exc:print("Input error:",exc)

if __name__=="__main__":main()
