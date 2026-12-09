# Bitcoin research round 15: complete policy semantics and reference-state binding

2026-12-09 | Research note 05 | [Research issue #1](https://github.com/Xoland82/bitcoin-post-quantum-research/issues/1)

## Scope and result

A finite synthetic model of four fixed credential slots and two rule epochs. A policy is an OR of nonempty credential-set conjunctions, each enabled from a specified epoch. The model fixes slot identities and considers only authorization-set semantics, not script execution, actual key or algorithm identity, arbitrary timelocks, Bitcoin wire format or consensus. It does not propose a new Bitcoin output type or a real cryptographic commitment. Empty policies are included as non-authorizing controls, not evidence of availability.

For each epoch e, let F_e be the family of enabled conjunctions, and M_e its inclusion-minimal members. The authorized coalitions are the upward closure of M_e. For a finite credential universe, two monotone policies have identical authorization semantics at e iff their inclusion-minimal authorized sets coincide: every authorized set contains a minimal member, and each minimal authorized set is uniquely determined by the authorization relation. Therefore a deterministic, unambiguous encoding of the ordered sequence of minimal families is a canonical representative of authorization semantics across the entire modeled epoch domain. This is a standard finite monotone Boolean function representation, not a novelty claim. A commitment covering only currently active paths cannot establish equivalence of all future recovery semantics. Normalization is valid only for the stated semantic equivalence: real policy metadata, exact algorithm/key binding, resource costs, path identity, wallet behavior and other effects may differ even when this toy authorization relation agrees.

The reference-state test separates complete-policy equality from reference view identity, outpoint, prior amount, unspent status and policy evaluation in the supplied rule epoch. It assumes an already trusted reference view and status; matching a view identifier is not evidence that a real view is authentic or current. The two compared policy encodings agree at epoch 0 but differ at epoch 1. SHA-256 digests of these two encodings differ; this is only an observed integrity comparison, not a cryptographic binding proof, collision test, or claim of SHA-256 resilience.

## Executed finite checks

Python 3.13.5 standard library, assertions enabled. All 256 subsets of eight selected clauses, 32 epoch/coalition states each. 8,192 state checks of canonical minimal-clause form against direct path evaluation. 65,536 ordered policy-pair comparisons of encoding equality against complete authorization-set equality; 144 distinct semantic classes and 576 equivalent ordered pairs including self-pairs. The finite reference fixture contains 1,024 combinations of claimed/reference fields, rule epoch and credential sets; 14 accepted, 1,010 rejected. All 512 stale-view-flag cases, 512 spent-flag cases and 512 wrong-policy cases rejected; these categories overlap and must not be summed. Zero assertion mismatches; second run byte-identical. Direct and normalized evaluations use the same synthetic semantics, same author; not independent replication. Reference flags are idealized inputs, not verified chain observations. No actual signatures, keys, wallets, live funds, network interaction or Bitcoin node execution. Run python check.py, compare stdout with result.json and verify SHA256SUMS.

## Primary-source applicability

Search excerpts checked 2026-12-09:
- https://bips.dev/341/ (Taproot signature message binds prior output scriptPubKey data, subject to sighash semantics).
- https://bips.dev/174/ (PSBT signer checks, including non-witness UTXO transaction identity).
- https://bips.dev/371/ (Taproot PSBT fields and prior-output amount considerations).
- https://bips.dev/360/ (P2MR, Draft; proposed script-tree output, not proof of activation or full PQ security).
- https://www.rfc-editor.org/rfc/rfc9955.html (informational hybrid signature properties).

No new pinned implementation audit, complete paper review or independent proof. Existing intentional Bitcoin sighash and script behavior is not identified as a vulnerability. A real candidate must bind exact output policy and algorithm/key identifiers, authenticate and resolve prevouts from the appropriate consensus view, handle reorganizations and state changes, establish sound transaction/authorization semantics and prove cryptographic binding and signature freshness. Resource costs and recovery effectiveness require separate evaluation. Next investigate reference-view transitions and revalidation of authorization under reorganizations and policy epochs in a bounded defensive model. No demonstrated improvement in Bitcoin security or recommendation to deploy.
