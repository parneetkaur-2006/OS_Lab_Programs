"""Logical-to-physical address translation using paging and segmentation."""
def paging():
    print("\n--- PAGING ---")
    page_size=int(input("Page size (>0): "))
    if page_size<=0: raise ValueError("Page size must be positive.")
    frames=[int(x) for x in input("Frame number for each page (use -1 for unmapped): ").split()]
    logical=int(input("Logical address (>=0): "))
    if logical<0: raise ValueError("Logical address cannot be negative.")
    page,offset=divmod(logical,page_size)
    print(f"Page number={page}; offset={offset}")
    if page>=len(frames) or frames[page]<0:
        print("Page fault/invalid unmapped page: no physical address.")
    else:
        physical=frames[page]*page_size+offset
        print(f"Frame={frames[page]}; physical address={frames[page]}*{page_size}+{offset}={physical}")

def segmentation():
    print("\n--- SEGMENTATION ---")
    n=int(input("Number of segments: "))
    if n<=0: raise ValueError("Number of segments must be positive.")
    table=[]
    for i in range(n):
        base=int(input(f"Segment {i} base: ")); limit=int(input(f"Segment {i} limit/length: "))
        if base<0 or limit<0: raise ValueError("Base and limit must be non-negative.")
        table.append((base,limit))
    seg=int(input("Segment number: ")); offset=int(input("Offset: "))
    if not 0<=seg<n or offset<0:
        print("Invalid segment reference or negative offset."); return
    base,limit=table[seg]
    if offset>=limit: print("Invalid reference: offset exceeds segment limit.")
    else: print(f"Physical address=base+offset={base}+{offset}={base+offset}")

if __name__=="__main__":
    try:paging(); segmentation()
    except (ValueError,EOFError) as exc:print("Input error:",exc)
