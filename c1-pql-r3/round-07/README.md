# C1-R3-07 — Alternate-path enforcement

2026-12-10 | BOUNDED for the finite Boolean model; CONDITIONAL for full-output enforcement.

## Question and sources
Does membership of an intended path imply that every spend path enforces the intended policy? Public baseline f64a6d590c8f2e5be0f52ca4e4ea65da9fcff6f3; inspected main 9aae898d7f286973a8b0c88bc8322680726b9c31. Complete recursive tree, reports 02–06 read, no round 07. Roadmap blob 850e7fa432b8472a9ceb005ca3ae0047d3b70319, R2 check.py blob 5191252a21752da012e67c72d5b11e84304 and R2 README blob 56d7a481508946d71b1d147b8d41c2ef7d6c41e3 match baseline (Git blob identifiers, not independently recomputed SHA256). R3-06 blob 339c69e9813c292f2946eaf501e0ea801fb8e262. R3-02 remains partial. R2 valid reconstructs root and checks trusted synthetic state, selected pair and signatures; it is not a generic membership-only verifier.

## Model and deduction
Let P_s(v) be the OR of selected cross-family conjunctions on a trusted four-bit verification mask v. Add one abstract path Q_e(v)=(v & e)==e for any requirement mask e in 0..15. Actual acceptance A=P_s OR Q_e. All intended paths remain present. Membership of any intended path therefore holds even if Q_e permits unauthorized acceptance. Universal enforcement requires for every executable path q and every admissible context/witness, Accept_q implies P_s under the same authenticated policy and context. In this restricted model Q_e implies P_s iff P_s(e): necessity follows by choosing v=e; sufficiency by monotonicity. Example s=1, intended mask 5, extra mask 1, v=1: intended membership true, actual acceptance true, policy false. Even a two-family extra path can violate a narrower policy (s=1,e=9,v=9). No hash collision or signature forgery required in the abstract model. These are not exploits against Bitcoin or R2.

## Executed offline experiment
Executed the following JavaScript in the available isolated ECMAScript runtime, no network or external dependencies during the experiment. Runtime version not exposed. The code below is the executed body (host text output function); replace text with console.log for a standalone JS runtime. No SHA256 computed for this snippet.

```js
let checks=0, unsafe=0, membership=0, full=0;
for(let s=1;s<16;s++) for(let extra=0;extra<16;extra++) {
 const edges=[[0,2],[0,3],[1,2],[1,3]];
 const intended=edges.filter((_,i)=>s>>i&1).map(([a,b])=>(1<<a)|(1<<b));
 const paths=[...intended,extra];
 for(let v=0;v<16;v++){
  const policy=intended.some(p=>(v&p)===p);
  const actual=paths.some(p=>(v&p)===p);
  const oracle=policy||((v&extra)===extra);
  if(actual!==oracle)throw Error("oracle");
  checks++;
  if(actual&&!policy)unsafe++;
 }
 membership++;
 if(intended.some(p=>(extra&p)===p))full++;
}
text({checks,unsafe,membership,full,unsafeTrees:membership-full});
```

Expected 15*16*16=3840 comparisons; observed 3840, zero oracle deviations. Observed 463 unauthorized acceptance combinations; 240 membership-positive configurations, 95 classified safe by the deductive criterion, 145 unsafe by that criterion. The configuration classification is calculated from the criterion, not independently aggregated from per-configuration counterexamples. Oracle shares the same policy computation; no independent implementation. Counts are finite model observations, not probabilities. Membership is modeled by construction, not cryptographic proof verification.

## Determination and limits
Membership-only sufficiency REJECTED. All-path implication necessary and sufficient for absence of unauthorized acceptance in the defined disjunctive model; availability is separate. Complete canonical root reconstruction plus authenticated prevout and binding can constrain the committed structure, but cannot alone establish semantics of every executable path. Require authenticated construction, complete path enumeration/semantics, no unmodeled fallback and correct enforcement at every path. No Bitcoin scripts, signatures, actual Merkle proofs, consensus, formal checker, independent replication or security improvement established. No baseline changes or admission to 51–80.

Next R3-08: distinguish chosen-tree collision, fixed-root second-preimage and commitment binding games; account for outer 32-byte root and shared dependencies.
