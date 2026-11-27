"""First/Best/Worst Fit, base-limit translation, and simplified swapping."""
def allocate(blocks, processes, method):
    remaining=blocks[:]; result=[]
    for pid,size in processes:
        candidates=[i for i,b in enumerate(remaining) if b>=size]
        if not candidates: result.append((pid,size,None)); continue
        if method=="First Fit": idx=candidates[0]
        elif method=="Best Fit": idx=min(candidates,key=lambda i:remaining[i])
        else: idx=max(candidates,key=lambda i:remaining[i])
        remaining[idx]-=size
        result.append((pid,size,idx))
    return result,remaining

def main():
    try:
        blocks=[int(x) for x in input("Memory block sizes (space-separated): ").split()]
        n=int(input("Number of processes: "))
        if not blocks or any(x<=0 for x in blocks) or n<=0: raise ValueError("Blocks and process count must be positive.")
        processes=[]
        for i in range(n):
            size=int(input(f"Size of P{i} : "))
            if size<=0: raise ValueError("Process sizes must be positive.")
            processes.append((f"P{i}",size))
        for method in ("First Fit","Best Fit","Worst Fit"):
            result,remaining=allocate(blocks,processes,method)
            print(f"\n{method}")
            for pid,size,idx in result:
                print(f"{pid} ({size}) -> Block {idx} " + (f"(allocated)" if idx is not None else "(not allocated)"))
            print("Remaining block sizes:",remaining)

        print("\n--- BASE-LIMIT ADDRESS TRANSLATION ---")
        base=int(input("Base address: ")); limit=int(input("Limit (length): ")); logical=int(input("Logical address: "))
        if base<0 or limit<0: raise ValueError("Base and limit must be non-negative.")
        if 0<=logical<limit: print(f"Physical address = {base}+{logical} = {base+logical}")
        else: print("Invalid logical address: outside segment limit.")

        print("\n--- SIMPLIFIED SWAPPING ---")
        memory=blocks[:]
        outgoing=int(input("Outgoing process allocated size to release: "))
        incoming=int(input("Incoming process size: "))
        if outgoing<0 or incoming<=0: raise ValueError("Invalid swapping sizes.")
        # Demonstration model: one block is freed, then incoming process is placed there if it fits.
        if not memory: print("No memory blocks available.")
        else:
            memory[0]+=outgoing
            print("After releasing outgoing process, memory:",memory)
            if memory[0]>=incoming:
                memory[0]-=incoming
                print("Incoming process allocated in released block. Memory after swap:",memory)
            else: print("Incoming process does not fit in released block. Memory:",memory)
    except (ValueError,EOFError) as exc:print("Input error:",exc)

if __name__=="__main__":main()
