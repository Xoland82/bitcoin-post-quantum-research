# Bitcoin post-quantum authorization research

Research collection | 2026-12-09 | Prepared for public review

This collection investigates complete authorization paths, dependency diversity, safe migration, recovery and semantic transaction binding for prospective post-quantum Bitcoin designs. It is not a BIP, a cryptographic library, an implementation, a recommendation to deploy, or proof of a new primitive. All experiments are finite synthetic models. No actual signatures, keys, live funds, network transactions or Bitcoin node execution. No measured Bitcoin risk probabilities or demonstrated cryptographic superiority. Existing mathematical methods are used; independent review and cryptographic reductions remain outstanding.

## Research sequence

| Round | Research question | Evidence included |
|---|---|---|
| 01–02 | All enabled paths must retain required assurance; distinct assumptions; threshold feasibility; migration ordering | Analytical summary only. Earlier numerical experiment claims are not independently replayed here and are omitted. |
| 03 | Monotone access structures: feasible iff no required legitimate available coalition is a subset of a prohibited coalition | 65,259 finite scenario pairs. |
| 04–05 | Controlled invariant safety, stable safe target, and guaranteed reach-and-stay | Round 05: 16,384 three-state arenas. No standalone Round 04 experiment claimed. |
| 06 | Fixed positive action durations and bounded safe reachability | 4,096 arenas; 86,016 comparisons. |
| 07 | Hard support-based safety and robust finite-horizon deadline probability | 2,401 configurations; 9,604 safety and 38,416 probability comparisons. |
| 08 | Persistent hidden regimes versus adaptive uncertainty; conditional versus marginal probabilities | 567 ordered model-pair/horizon cases. |
| 09 | Dependency loss and minimal assurance cut sets in OR-of-AND policies | 2,560 comparisons. Loss of assurance is not proof of forgery. |
| 10 | Semantic binding by surviving checks, fixed-intent projection model | 49,152 pair/survivor comparisons. |
| 11 | Two-family recovery feasibility under separate security and availability failures | 32,901 path families. See note 01. |
| 12 | Common binding factor cannot be repaired by downstream-only authentication | 65,536 shared-factor cases and 65,536 separate direct-map cases. See note 02. |

## Main analytical conditions

- An authorization path is an AND of checks and the enabled paths form an OR. Every enabled path needs a surviving sufficient check under each admitted security-loss scenario, with sound common binding and enforcement. Empty path sets do not establish availability.
- A monotone policy separating forbidden coalitions B from required available coalitions G exists iff no G is contained in any B. For a uniform k-of-n rule, k>f and k<=n-f-a under disjoint excluded compromised and unavailable credentials; n>=2f+a+1. These are idealized policy conditions, not cryptographic security claims.
- In a finite safety game with nonempty successor sets, W is the greatest fixed point of safe states intersected with controlled predecessors. H is the corresponding greatest invariant of the safe goal. The least fixed point of H union (W intersect controlled predecessors) gives guaranteed reach-and-stay. Bounded durations require positive action costs and safe in-flight transitions. Real Bitcoin delay and adoption are not bounded by this model.
- Robust reach probability can be optimized within hard-safe policies. Per-step rectangular uncertainty and fixed hidden regimes are not interchangeable. Marginal success bounds do not imply history-conditional bounds. Deadline-miss tolerance is not compromise tolerance.
- Every possible surviving check subset must jointly authenticate enough semantic information to distinguish unauthorized intents. A common representation that loses required information cannot be repaired by functions solely of that representation.

## Reproduction

Run `python check.py` in any experiment directory, compare stdout to `result.json`. Python 3.13.5, standard library, assertions enabled. All nine included programs were replayed and reproduced their result bytes for this release preparation. Round 03 has a private header removed, without changing executable logic; its public source hash reflects that edit. REPLAY.json identifies the exact public artifact hashes; SHA256SUMS covers the collection. All comparisons are same-author checks under finite assumptions, not independent replication. Results have different scopes and must not be aggregated into a security metric. No license grant is specified here.

## Public primary sources and research context

- Bitcoin protocol proposals: https://github.com/bitcoin/bips/tree/c1adae92e056679a24d0849d46a9909e5f3cbf93 (BIPs 32, 141, 174, 340–342, 360, 361, 380; 360 and 361 are draft in this pinned version).
- Bitcoin Core versioned source: https://github.com/bitcoin/bitcoin/tree/f0de87f040621468b956f01f526a43a010310501 (static source review only).
- SHRINCS draft: https://github.com/SHRINCS/shrincs-bip/blob/cfc4ea642bafec5fa441f64904e312fec03469c5/SHRINCS.md (draft, author-reported sizes and ongoing proof work, nonstandard parameters).
- Proposed Bitcoin cryptography upgrade: https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338 (discussion, not activation).
- NIST FIPS 204/205: https://csrc.nist.gov/pubs/fips/204/final and https://csrc.nist.gov/pubs/fips/205/final.
- NIST crypto agility: https://csrc.nist.gov/pubs/cswp/39/upd1/considerations-for-achieving-crypto-agility/final.
- Hybrid signatures and protocol prehash: https://www.rfc-editor.org/rfc/rfc9955.html and https://www.rfc-editor.org/rfc/rfc9958.html.
- Robust decision processes: https://doi.org/10.1287/moor.1040.0129 and https://doi.org/10.1287/opre.1050.0216.

Source links identify prior art and scoped input, not a complete literature review or proof of applicability. The next steps are actual protocol semantics, cryptographic reduction, resource analysis, safe recovery, independent review and separately scoped implementation testing.
