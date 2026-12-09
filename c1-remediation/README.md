# C1 architecture revision — complete tree binding precursor

2026-12-09 | Remediation of rounds 37–40 and 49–50; not admission to rounds 51–80.

## Version reconciliation

Re-read BIP 360 at https://github.com/bitcoin/bips/blob/c1adae92e056679a24d0849d46a9909e5f3cbf93/bip-0360.mediawiki , blob 7f8ab5f1fad8ee4957d25e1133816dd5d113cb7b. Draft 0.13.0 dated December 4 restores script execution for depth-zero trees; 0.12.0 had skipped execution. Older descriptions of depth-zero automatic acceptance are historical. The current draft still uses a 32-byte root and future leaf semantics do not themselves enforce PQ signatures. The open, unmerged https://github.com/bitcoin/bips/pull/2398 at head 65722eafdf7ca42a8461d1df0c7367169da86ff9 has depth-zero assumptions that require reconciliation. PR 2395 (PQ script proposal) was read as closed and unmerged, head 5edc019bb23f2e604657b071e51ebaf188ec2c57. No activation or consensus implementation is inferred.

## Candidate requirement

A future output could commit to a 32-byte Merkle root of all intended paths rather than directly expose C0's 96-byte policy digest as a witness program. This resolves the length conflict only at the representation level. No actual output or leaf version is assigned, no executable Bitcoin script or witness is produced. Large signatures still require separately specified verification rules. The outer SHA-256 root is a common security dependency: a 96-byte inner digest does not transmit its full binding strength through a 32-byte root. A fixed-funded-root second-preimage game and chosen-tree collision game must be distinguished. No composite NIST category or security superiority is established.

A selected leaf's membership is insufficient to certify that every other path enforces the required hybrid policy. The proposed wallet construction and future verifier obligation is to derive the entire canonical tree from the authenticated policy opening, compare its root to the authenticated prevout, and enforce the selected path under the appropriate rules. Critically, a verifier on only the intended leaf cannot constrain another leaf that bypasses it. Whole-output protection therefore remains conditional on authenticated construction, verification of all paths and binding of the root; it is not guaranteed for arbitrary outputs carrying one compliant leaf. Do not fund this research fixture.

## Executed finite check

Synthetic tagged SHA-256 tree with research-only tags C1/Leaf and C1/Branch, not TapLeaf/TapBranch or Bitcoin wire format. Three fixed policy modes from round 21, four candidate cross-family leaves and one abstract other leaf per mode. Mode-dependent 96-byte digest fixture from one-byte mode, not real policy openings or keys. Enumerate ordered combinations (fixed universe order) of 1, 2 and 4 distinct leaves, one predetermined balanced shape per size. Of 60 cases, exactly three expected trees matched, 57 were rejected, zero assertion deviations, byte-identical replay. This checks only this enumerated domain, not all permutations, duplicates, tree shapes, collision resistance, malformed witnesses, real signature verification or consensus. Root length 32 bytes. Same-author reference comparison, no independent validation. Run python check.py, compare stdout with result.json and verify SHA256SUMS.

## Decision

C1 remains a design precursor. The prior 23–50 determination is unchanged. Next require an exact future verification interface with canonical policy opening, complete tree derivation, verified prevout and resource limits, plus separately authorized isolated engineering, machine-checked proof and independent critique. No deployment, new BIP, security improvement or external endorsement claimed.
