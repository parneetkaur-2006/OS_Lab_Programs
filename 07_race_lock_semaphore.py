"""Compare unprotected, Lock, and Semaphore-protected shared counter updates."""
from threading import Thread, Lock, Semaphore
from time import perf_counter

THREADS=4
INCREMENTS=100_000

def run(mode):
    counter=[0]
    lock=Lock(); semaphore=Semaphore(1)
    def worker():
        for _ in range(INCREMENTS):
            if mode=="unsafe":
                counter[0]+=1
            elif mode=="lock":
                with lock: counter[0]+=1
            else:
                semaphore.acquire()
                try: counter[0]+=1
                finally: semaphore.release()
    start=perf_counter()
    ts=[Thread(target=worker) for _ in range(THREADS)]
    for t in ts:t.start()
    for t in ts:t.join()
    return counter[0],perf_counter()-start

def main():
    expected=THREADS*INCREMENTS
    print(f"Same workload: {THREADS} threads x {INCREMENTS:,} increments = {expected:,} expected.")
    for mode in ("unsafe","lock","semaphore"):
        result,duration=run(mode)
        print(f"{mode:10} result={result:,} | expected={expected:,} | time={duration:.4f}s")
    print("Note: CPython's GIL may make a simple counter appear correct in some runs; absence of an observed mismatch does not prove race freedom.")
    print("Lock and Semaphore(1) both provide mutual exclusion here; semaphore can also allow a configured number of concurrent permits.")

if __name__=="__main__": main()
