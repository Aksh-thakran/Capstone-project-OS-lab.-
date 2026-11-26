def bankers_safety(available, allocation, maximum):
    """Banker's safety test. Matrices are process x resource."""
    if len(allocation)!=len(maximum) or any(len(a)!=len(available) for a in allocation+maximum):
        raise ValueError("Allocation/maximum matrix dimensions do not match")
    if any(a>m for row_a,row_m in zip(allocation,maximum) for a,m in zip(row_a,row_m)):
        raise ValueError("Allocation cannot exceed maximum claim")
    need=[[m-a for m,a in zip(mr,ar)] for ar,mr in zip(allocation,maximum)]
    work=available[:]; finish=[False]*len(allocation); sequence=[]
    changed=True
    while changed:
        changed=False
        for i in range(len(allocation)):
            if not finish[i] and all(n<=w for n,w in zip(need[i],work)):
                work=[w+a for w,a in zip(work,allocation[i])]
                finish[i]=True; sequence.append(f"P{i}"); changed=True
    return {"safe":all(finish),"sequence":sequence if all(finish) else [],"need":need}
