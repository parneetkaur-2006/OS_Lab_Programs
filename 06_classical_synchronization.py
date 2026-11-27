"""Finite Producer-Consumer, Readers-Writers, and Dining Philosophers demos."""
from collections import deque
from threading import Thread, Lock, Semaphore
from time import sleep

def producer_consumer():
    print("\n--- PRODUCER-CONSUMER ---")
    capacity=3; buffer=deque(); mutex=Lock()
    empty=Semaphore(capacity); full=Semaphore(0)
    def producer():
        for item in range(1,6):
            empty.acquire()
            with mutex: buffer.append(item); print(f"Produced {item}; buffer={list(buffer)}")
            full.release()
    def consumer():
        for _ in range(5):
            full.acquire()
            with mutex: item=buffer.popleft(); print(f"Consumed {item}; buffer={list(buffer)}")
            empty.release()
    a=Thread(target=producer); b=Thread(target=consumer)
    a.start(); b.start(); a.join(); b.join()

def readers_writers():
    print("\n--- READERS-WRITERS (reader-preference demonstration) ---")
    count_lock=Lock(); resource=Lock(); readers=0; data={"value":0}
    def reader(name):
        nonlocal readers
        with count_lock:
            readers+=1
            if readers==1: resource.acquire()
        print(f"{name} reads value={data['value']}")
        with count_lock:
            readers-=1
            if readers==0: resource.release()
    def writer():
        with resource:
            data["value"]+=1; print("Writer updates value to",data["value"])
    ts=[Thread(target=reader,args=(f"Reader-{i}",)) for i in range(2)]
    for t in ts:t.start()
    for t in ts:t.join()
    w=Thread(target=writer); w.start(); w.join()

def dining_philosophers():
    print("\n--- DINING PHILOSOPHERS (ordered fork acquisition) ---")
    forks=[Lock() for _ in range(5)]
    def philosopher(i):
        left=i; right=(i+1)%5
        first,second=sorted((left,right))
        with forks[first]:
            with forks[second]:
                print(f"Philosopher {i} eats (finite one-time turn).")
    ts=[Thread(target=philosopher,args=(i,)) for i in range(5)]
    for t in ts:t.start()
    for t in ts:t.join()

if __name__=="__main__":
    producer_consumer(); readers_writers(); dining_philosophers()
    print("\nDiscussion: resource ordering prevents circular wait in dining demo. Reader preference can starve writers under continuous readers; fairness depends on scheduling policy.")
