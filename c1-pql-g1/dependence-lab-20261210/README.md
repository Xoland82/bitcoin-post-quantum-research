# G1 supplementary lab — joint ranking bounds and exact distribution enumeration

Date: 2026-12-10. Baseline: `88a14734bb38421d83cee42c5947e49cca0922d6`. Supplementary checkpoint for G1-09/20/25/26/29; not a completed numbered round.

## Mathematical scope

Keep the previous definitions X=(A AND B) OR (C AND D), Y=A AND (B OR C). All four events have equal marginal probability p; their joint distribution is unrestricted. Both systems are evaluated on the SAME joint distribution. Define Delta=P(X)-P(Y).

**Sharp joint difference bound:** -min(p,1-p) <= Delta <= min(p,1-p).

Proof: X minus Y implies C AND D AND NOT A. Y minus X implies A AND C AND NOT B AND NOT D. Hence each exclusive event has probability <= min(p,1-p), using the equal marginals and complements. Delta equals the difference of these two nonnegative probabilities. For sharpness let E and H have probability p with P(E intersect H)=max(0,2p-1), e.g. opposite tails of a uniform variable. For the upper extremum set A=B=E and C=D=H: X=E union H, Y=E. For the lower extremum set A=C=E and B=D=H: X=E intersect H, Y=E. Both differences attain the claimed limits. Mixtures of these joint distributions preserve marginals and attain the intervening differences. This is a model-specific derivation using elementary probability, not a claim of novelty in mathematics.

Under mutual independence P(X)=2p^2-p^4, P(Y)=2p^2-p^3, Delta=p^3(1-p)>=0. Without independence no universal ranking follows. At p=1/2 either architecture can have a 50 percentage-point advantage under different admissible distributions.

## Executable offline laboratory

Enumerate every histogram of n equally weighted outcomes over the 16 Boolean survival states, for n=4,6,8. Each histogram is counted once, unlike the earlier ordered enumeration. Count equivalent ordered sequences by multinomial coefficients; equal marginals at k/n imply exactly binomial(n,k)^4 ordered sequences, providing a separate combinatorial oracle. Compare integer extrema, joint differences, bounds and count identities. Two deliberately false hypotheses (X always at least Y; X and Y always equal) must be rejected. This is exact finite enumeration, not Monte Carlo or real-world data.

| n | all distinct histograms | equal-marginal histograms | equivalent ordered equal-marginal sequences | checks | violations |
|---:|---:|---:|---:|---:|---:|
| 4 | 3876 | 92 | 1810 | 319 | 0 |
| 6 | 54264 | 624 | 263844 | 1931 | 0 |
| 8 | 490314 | 3258 | 44916498 | 9849 | 0 |

The exact function archived in [experiment.js](experiment.js) was executed in an isolated ECMAScript tool. Runtime version was not exposed. [result.json](result.json) contains the actual output, including counts and negative controls. Offline replay: `node experiment.js`. Node CLI was not executed in this session. No dependencies, network, keys, wallets, live assets or protocol changes. Same project/AI-assisted authorship; external independent replication remains open.

## Research interpretation and gates

This lab addresses correlation uncertainty and dependence robustness only. It does not estimate Bitcoin availability or cryptographic failure probability, validate geology, prove consensus compatibility, or show real security gains. Existing [G1 dependence checkpoint](../dependence-bounds-20261210/README.md) remains unchanged. Next steps: unequal marginal probabilities, admissible pairwise constraints and formal LP dual certificates on synthetic distributions, within the existing G1 scope. Preserve separate formal release, rights and patent gates; this publication adds no license grant.
