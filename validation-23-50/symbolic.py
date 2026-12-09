"""Propositional checks, not a cryptographic proof or implementation refinement."""
import json
from sympy import symbols, And, Or, Not, __version__
from sympy.logic.inference import satisfiable

B=symbols('b0:4'); U=symbols('u0:4'); V=symbols('v0:4'); F=symbols('f0:4')
paths=((0,2),(0,3),(1,2),(1,3))
policies=((paths[0],),(paths[0],paths[3]),paths)
def p(xs,ps): return Or(*(And(*(xs[i] for i in path)) for path in ps))
checks={}
for n,ps in enumerate(policies,1):
    # Ideal acceptance with no fully compromised path and no surviving fresh forgery.
    hypotheses=[Not(p(B,ps)),p(V,ps)]
    hypotheses += [Or(Not(V[i]),B[i],F[i]) for i in range(4)]
    bad=And(*hypotheses,*(Not(f) for f in F))
    checks[f'mode{n}_no_survivor_forgery']=satisfiable(bad) is False
    honest=tuple(And(Not(B[i]),Not(U[i])) for i in range(4))
    checks[f'mode{n}_family_outage']=satisfiable(And(p(honest,ps),U[0],U[1])) is False
    checks[f'mode{n}_same_family_only']=satisfiable(And(p(B,ps),Not(B[2]),Not(B[3]))) is False
assert all(checks.values())
print(json.dumps(dict(sympy=__version__,scope='finite propositional implications with assumed freshness; not cryptographic or machine-checked reduction',checks=checks,total=len(checks),mismatches=0),indent=2))
