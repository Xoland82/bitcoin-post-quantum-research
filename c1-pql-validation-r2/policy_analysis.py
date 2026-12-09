"""Exhaustive abstract availability and compromise model; not an attack simulation."""
import itertools as it,json
P=list(it.product(range(2),range(2,4)))
def run():
    rows=[]
    for s in range(1,16):
        edges=[(1<<a)|(1<<b) for j,(a,b) in enumerate(P) if s>>j&1]
        ok=lambda m:any(m&e==e for e in edges)
        cuts=[m for m in range(16) if not ok(15^m)]
        k=min(m.bit_count() for m in cuts)
        assert min(m.bit_count() for m in range(16) if ok(m))==2
        assert not ok(3) and not ok(12)
        assert (k==2)==(s in (6,7,9,11,13,14,15))
        rows.append(dict(selector=s,paths=len(edges),min_loss_cut=k,tolerates_any_one_slot_loss=k>=2,retains_path_under_every_one_loss_per_family=s==15))
    return {'scope':'abstract fixed graph, no custody or cryptographic compromise evidence','policies':rows,'single_slot_loss_tolerant':sum(r['tolerates_any_one_slot_loss'] for r in rows)}
if __name__=='__main__':print(json.dumps(run(),indent=2))
