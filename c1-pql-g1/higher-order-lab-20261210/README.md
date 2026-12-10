# G1 supplementary checkpoint — higher-order dependence and exact LP certificates

Date: 2026-12-10. Baseline: `f410fa584d5a5af6c4d015e2969d1949567546f9`. G1-09/20/21/25/26/29; not a numbered completed round. Original AI-assisted defensive mathematical research, no license grant.

## Problem and result
Use X=(A AND B) OR (C AND D), Y=A AND (B OR C) on one common joint distribution of four Boolean survival indicators. Let Delta=P(X)-P(Y). Under unrestricted dependence with equal marginals p=1/2 the earlier checkpoint gives Delta in [-1/2,1/2]. Here add pairwise independence: every marginal is 1/2, every pair intersection is 1/4; mutual independence is NOT assumed.

Exact attainable ranges:
- P(X) in [1/3,1/2].
- P(Y) in [1/4,1/2].
- Delta in [0,1/6].
These are separate extrema over the same admissible family, not simultaneously attainable in general.

Hence in this model pairwise independence rules out a reversal, but does not uniquely determine availability or the ranking advantage. Under mutual independence the values are 7/16, 3/8, 1/16. The worst-case availability of X exceeds that of Y by 1/12 in this particular uncertainty family, not a general architecture or cryptographic security guarantee.

## Exact proof method
For each of 16 Boolean states i, let f_i be the eleven features (1,A,B,C,D,AB,AC,AD,BC,BD,CD). Probability weights w_i satisfy w_i>=0 and sum_i w_i f_i=b=(1,1/2,1/2,1/2,1/2,1/4,1/4,1/4,1/4,1/4,1/4). For an objective c_i (X,Y,Delta or its negative), any vector y with f_i dot y <= c_i for every i provides the lower bound b dot y. An admissible witness w with matching objective proves sharpness by weak duality. Upper bounds use the negative objective. Six rational certificates were found using scipy.optimize.linprog (HiGHS) in the separate Python tool, then checked without floating-point optimization in the executable ECMAScript lab. Certificates use integer coefficients scaled by 3, weights scaled by 24 and target marginals scaled by 4. All inequalities, nonnegativity, moments and primal/dual equalities are checked exactly with small integers. The result file contains all coefficients and witnesses. Python/SciPy version not recorded in this run; the standalone integer verifier needs no solver or external dependency.

For all states, Delta's indicator difference equals CD-AC+ABC(1-D). Consequently, for any common distribution with P(CD)>=P(AC), the difference is nonnegative. In particular equal marginal p and pairwise independence imply this for every p, not just 1/2. The numeric extrema above apply only at p=1/2.

## Higher-order counterexample
Uniform even-parity and odd-parity state families both have all nonempty proper-subset intersection moments exactly 2^(-|S|). They therefore agree through order three, but X availability equals 3/8 and 1/2 respectively, while Y equals 3/8 in both cases. This follows from inclusion-exclusion: X=AB+CD-ABCD and Y=AB+AC-ABC in indicator notation. With all moments through order three fixed at independent p=1/2 values, the four-way intersection lies in [0,1/8]; parity families attain both endpoints. Thus the exact ranges under 3-wise independence are X in [3/8,1/2], Y=3/8, Delta in [0,1/8]. No assumption that pairwise or three-wise independence is measured in a real system.

## Execution and limitations
The exact function archived in experiment.js ran in the isolated ECMAScript tool. 319 integer checks, 0 violations; all three deliberately invalid certificate/witness/bound controls rejected. Six primal/dual certificates and both parity examples are recorded in result.json. Replay: node experiment.js (Node CLI not executed here; runtime version of isolated tool not exposed). Numerical solver output is discovery, integer certificates are the proof; this is not a proof-assistant theorem or external independent replication. Prior art: elementary Boolean inclusion-exclusion and linear-programming weak duality; no claim of mathematical novelty. No live assets, network transactions, real keys, attack procedures, field geology, protocol changes, deployment of cryptographic code or real Bitcoin availability/security measurement. Continue existing roadmap with heterogeneous marginals and bounded dependence intervals; retain all publication, rights and release gates.
