# Bitcoin post-quantum authorization: diversity and recovery feasibility

Research note 01 | 2026-12-09 | Research candidate, not a BIP or implementation

## Abstract

A post-quantum authorization policy must address not only signature unforgeability, but also all permitted spending paths and legitimate recovery. This note examines a finite monotone policy model inspired by Bitcoin's proposed post-quantum transition. Under a simplified failure-domain model, using two different signature families in a mandatory conjunction does not tolerate the loss of either signer. Adding a third signer whose algorithm shares a critical assumption with an existing signer does not necessarily restore feasibility. A four-key policy with two keys per family can satisfy both structural requirements under the stated assumptions. The result is a special case of known monotone access structures; no novelty or security of a concrete Bitcoin protocol is claimed.

## Model and theorem

Let a policy be an OR of nonempty paths, each a conjunction of checks using fixed, committed keys. Each check has a set of necessary assurance obligations. For each admitted failed obligation, every path must retain at least one check whose modeled guarantee is unaffected. Separately, after losing any one signing credential, at least one complete authorized path must remain available. Common transaction binding and verification assumptions are held intact. The signing credentials are assumed available independently for the availability test; loss of a security assurance is not itself modeled as loss of the ability to sign. No statement about simultaneous compromise plus unavailability of an entire algorithm family is made.

Consider two families A and B such that loss of either family's modeled security guarantee must be tolerated. Every path must include at least one check from both families. To tolerate any a independently unavailable credentials, each family needs at least a+1 distinct signing credentials: otherwise loss of all credentials in that family leaves no permissible path. Conversely, if each family has at least a+1 available-at-baseline credentials, the conjunction of the two per-family disjunctions meets these structural conditions after any a individual credential outages. Thus the minimum in this two-family abstraction is 2(a+1) credentials. This is a feasibility statement, not an actual cryptographic reduction.

For a=1, use A1, A2, B1, B2. Two disjoint cross-family paths (A1 AND B1) OR (A2 AND B2) suffice in this single-outage model. Allowing all four cross-family pairs also tolerates any one outage in each family, a stronger availability scenario. Independent keys do not imply independent custody, implementations or devices. No path is safe if a necessary common protocol assurance fails.

A three-credential example: ML-DSA-like A depends on module-lattice assumptions and SHAKE; SHA2-based SLH-DSA-like B depends on SHA-2; SHAKE-based SLH-DSA-like C depends on SHAKE. When the modeled SHAKE obligation is lost, only B retains its modeled guarantee. Every safe path must therefore include B, contradicting availability after loss of B. This is a conservative family-level abstraction, not a claim that any actual hash property has failed or that every member of a family would be affected by the same cryptanalysis.

## Reproducible finite verification

Python 3.13.5, standard library only. Run `python check.py > replay.json` and compare to `result.json` (exact bytes require the same Python version and LF line endings). Assertions must be enabled. Two evaluations of each policy compare the per-path criteria against acceptance of each modeled compromised and available set. The feasibility oracle also checks whether the set of all safe paths covers every required available set.

| Configuration | Nonempty path families | Feasible families |
|---|---:|---:|
| Two credentials, one per family | 7 | 0 |
| Three credentials, two share SHAKE | 127 | 0 |
| Four credentials, two per family | 32,767 | 322 |
| Total | 32,901 | 322 |

Zero assertion mismatches; rerun was byte-identical. Counts include logically redundant path families, not distinct Boolean policies and not probabilities. Both evaluations have the same author and assumptions. No independent replication, actual signatures or Bitcoin node execution occurred.

SHA-256:
- `check.py`: `5f866ee943051e989f118b95d7cfa738c2777d14acf5d9dfe0bec6ebdf11fe58`
- `result.json`: `c1447bf43cbc66ed1d2a033d12667dffcd55ff5c745f967cdfb48e475c06ef19`

## Bitcoin applicability and resource limits

As a matched nominal category-3 reference, ML-DSA-65 has a 3,309-byte signature and 1,952-byte public key, and SLH-DSA-SHA2-192s has a 16,224-byte signature and 48-byte public key (RFC 9958, tables 2–4). A selected cross-family pair of raw signatures totals 19,533 bytes; with both raw public keys, 21,533 bytes. This is not a serialized witness, transaction weight, performance measurement or recommended consensus encoding. Redundancy in committed paths need not increase the count of signatures used per spend, but increases key management and commitment complexity; actual costs remain unknown. Both signatures exceed the current BIP 342 normal stack element size limit of 520 bytes, so this is not a drop-in tapscript construction. BIP 360 is a proposed output type; BIP 361 is a proposed migration and sunset mechanism. Neither establishes that the above construction is valid under deployed Bitcoin rules.

The next proof gate is an explicit output/cohort and consensus-valid authorization specification with full transaction semantics, fixed key commitments, domain separation, replay and downgrade protection, correct recovery, and worst-case verifier bounds. Every surviving check must bind the required authorization equivalence class, with a matching unforgeability reduction and explicit quantum adversary/oracle model. A shared prehash or enforcement layer may defeat diversity assumptions. No live funds, network transactions, attack implementation or deployment are involved.

## Public sources

Accessed 2026-12-09. Standards and design proposals are not evidence of deployment or measured effectiveness.

- NIST FIPS 204: https://csrc.nist.gov/pubs/fips/204/final
- NIST FIPS 205: https://csrc.nist.gov/pubs/fips/205/final
- NIST CAVP prerequisites: https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program/prerequisites
- IETF RFC 9958, tables 2–4: https://www.rfc-editor.org/rfc/rfc9958.html
- IETF RFC 9955, sections 1.3 and 2: https://www.rfc-editor.org/rfc/rfc9955.html
- Bitcoin BIP 341: https://github.com/bitcoin/bips/blob/c1adae92e056679a24d0849d46a9909e5f3cbf93/bip-0341.mediawiki
- Bitcoin BIP 342: https://github.com/bitcoin/bips/blob/c1adae92e056679a24d0849d46a9909e5f3cbf93/bip-0342.mediawiki
- Bitcoin BIP 360: https://github.com/bitcoin/bips/blob/c1adae92e056679a24d0849d46a9909e5f3cbf93/bip-0360.mediawiki
- Bitcoin BIP 361: https://github.com/bitcoin/bips/blob/c1adae92e056679a24d0849d46a9909e5f3cbf93/bip-0361.mediawiki
- Bitcoin cryptography upgrade design discussion: https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338

## Status

Mathematical feasibility in a finite abstraction: checked internally. Cryptographic proof, independent review, Bitcoin consensus integration, recovery implementation, performance and real-world security: not established. This note is a research contribution only. No license selection or official Bitcoin endorsement is asserted.
