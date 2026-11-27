"""Single-thread versus worker-thread workload and threading concepts."""
from threading import Thread, get_ident
from time import perf_counter

def work(numbers):
    return sum(x*x for x in numbers)

def main():
    count=600_000
    data=list(range(count))
    chunks=[data[i::4] for i in range(4)]
    start=perf_counter()
    baseline=work(data)
    single_time=perf_counter()-start
    results=[None]*len(chunks)
    def worker(index,chunk):
        print(f"Worker {index}: thread ID={get_ident()}, processing {len(chunk)} values")
        results[index]=work(chunk)
    start=perf_counter()
    threads=[Thread(target=worker,args=(i,chunk)) for i,chunk in enumerate(chunks)]
    for t in threads:t.start()
    for t in threads:t.join()
    multi_time=perf_counter()-start
    threaded=sum(results)
    print(f"Single result={baseline}; time={single_time:.4f}s")
    print(f"Threaded result={threaded}; time={multi_time:.4f}s")
    print("Same result:",baseline==threaded)
    print("\nConcepts:")
    print("- User-level threads: managed by a user-space runtime/library.")
    print("- Kernel-level threads: managed/scheduled by the operating-system kernel.")
    print("- Models: many-to-one, one-to-one, and many-to-many.")
    print("- Benefits: responsiveness, shared address space, overlapping I/O.")
    print("- Concurrency is overlapping progress; parallelism is simultaneous execution.")
    print("- Risks/costs: races, deadlocks, context switching and coordination overhead.")
    print("- In standard CPython, the GIL can limit parallel execution of CPU-bound Python bytecode.")

if __name__=="__main__":main()
