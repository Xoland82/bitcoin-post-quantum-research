# Bitcoin research round 22: policy record and commitment precursor

2026-12-09 | Candidate C0, policy-record research revision 1 | Exploratory, not a BIP or deployable protocol.

## Scope and design

Continue the round 21 candidate and retain all three policy modes. The bounded reference record includes a fixed domain/version prefix (10 bytes), a one-byte policy mode, four fixed slots (A0,A1,B0,B1), each with slot and algorithm identifiers (one byte each) and a two-byte big-endian length, then the associated public-key byte strings. Two ML-DSA-65-shaped placeholders of 1,952 bytes and two SLH-DSA-SHA2-192s-shaped placeholders of 48 bytes occupy 4,000 bytes. Total record size is 4,027 bytes. Algorithm and mode identifiers are research-local, not assigned protocol identifiers. Same-family duplicate byte strings are rejected; equality/inequality of byte strings does not establish valid or independently generated public keys. The record carries all four slots even in the single-pair baseline to isolate policy-mode comparison, not to optimize its size. The version and slot rules are fixed by the experimental decoder.

Unique decoding on the valid typed record domain follows from the fixed field boundaries and exact header checks; encoding equality entails equality of mode and ordered key bytes. The policy identities remain distinct. This is a semantic encoding property, not authentication. No real key validation, signature verification, signer independence, prevout authentication, chain binding, upgrade activation or consensus serialization is supplied.

As a research-only commitment fixture, concatenate SHA-384(domain_A || record) and 48 bytes of SHAKE256(domain_B || record), using distinct fixed labels with a null terminator. This produces 96 bytes, not a chosen Bitcoin output format. For any two different valid records with equal concatenated digest, both component digest equalities must hold. The implication is exact; it does not prove that finding such a pair is computationally infeasible, that the hash functions are independent, or that a nominal security category is attained. If an appropriate binding game and surviving component assumption are justified, a combined collision yields a collision for that component; a full protocol reduction and target-specific second-preimage/quantum analysis remain open. No hiding property is claimed. Shared canonical encoding and verification remain common dependencies. The fixture does not implement a consensus opening verifier. A future verifier would need authenticated output commitment, canonical opening, exact digest comparison, current rules and the complete required signature path.

## Executed finite checks

Python 3.13.5 standard library, assertions enabled. Three policy modes and ordered distinct selections from three placeholder strings per family (108 records). 108 distinct encodings, 108 distinct fixture digests, 108 successful round trips, 11,664 ordered encoding-equality comparisons. 436,968 negative parser fixtures rejected (all strict prefixes, two suffixes, sixteen fixed slot-header bit changes and an unsupported mode per record). Zero assertion mismatches; second run byte-identical. Counts describe selected finite fixtures, including repeated invalid prefixes, not unique vulnerabilities or cryptographic security estimates. The digest inequality control compares two different complete fixtures, not a single-field differential proof. Decoder calls the same encoder to check canonicality; no independent parser or real key validation. No real cryptography beyond standard-library hashing of synthetic bytes, no signatures, Bitcoin execution, wallets or funds. The SHA256SUMS manifest covers executed source and result. Run python check.py and compare stdout to result.json.

## Sources and next gate

Scoped source retrieval 2026-12-09:
- https://csrc.nist.gov/pubs/fips/204/final and https://csrc.nist.gov/pubs/fips/205/final (standard landing/search excerpts, not a full normative audit).
- https://www.rfc-editor.org/rfc/rfc9958.html (tables 3–4, key and signature sizes).
- https://www.rfc-editor.org/rfc/rfc9955.html (informational, sections 1.3.1–1.3.4 on hybrid authentication, proof composability and non-separability).
- https://bips.dev/341/ (tagged hashing and output commitment context; search excerpt, not a proposed change to Taproot).
- https://csrc.nist.gov/pubs/sp/800/185/final (tuple-hashing prior art); https://www.nist.gov/news-events/news/2026/10/sha-3-derived-functions-draft-revision-of-sp-800-185-available-public-comment (draft revision announced; direct draft page retrieval failed, no detailed draft-specific claim admitted).
- https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program/prerequisites (algorithm dependency information).

No new primitive, matched security claim, resource feasibility or independent review demonstrated. The 96-byte digest and 4,027-byte record are fixture sizes, not transaction weight or proof of consensus compatibility. Next round 23 must define a canonical signed authorization record and independently checked parsing tied to the policy opening and authenticated prevout. Review the binding game before selecting an actual commitment or output format.
