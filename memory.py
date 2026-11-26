def allocate(blocks, requests, strategy="first"):
    """Allocate each request to one free block; returns allocation trace and leftovers."""
    if any(x<=0 for x in blocks+requests): raise ValueError("Block and request sizes must be positive")
    if strategy not in {"first","best","worst"}: raise ValueError("Unknown allocation strategy")
    remaining=list(blocks); trace=[]
    for rid,size in enumerate(requests,1):
        candidates=[i for i,b in enumerate(remaining) if b>=size]
        if not candidates: trace.append({"request":rid,"size":size,"block":None,"waste":None}); continue
        if strategy=="first": idx=candidates[0]
        elif strategy=="best": idx=min(candidates,key=lambda i:remaining[i])
        else: idx=max(candidates,key=lambda i:remaining[i])
        waste=remaining[idx]-size; remaining[idx]=waste
        trace.append({"request":rid,"size":size,"block":idx+1,"waste":waste})
    return trace,remaining
