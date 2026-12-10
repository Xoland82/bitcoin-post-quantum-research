# Counterexample and negative-result register

2026-12-10 | Selected results at 00920ebc844b4512c3bee81f836066bd3116496e. Each is limited to its original model.

| ID | Rejected interpretation | Evidence and scope |
|---|---|---|
| NEG-01 | Unrestricted encoder/parser inverse | [R3-02/03](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/00920ebc844b4512c3bee81f836066bd3116496e/c1-pql-r3/round-03/README.md): duplicate within-family strings encode but fail parsing; restricted domain inverse remains conditional on types |
| NEG-02 | Parsing proves key validity | [R3-02](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/00920ebc844b4512c3bee81f836066bd3116496e/c1-pql-r3/round-02/README.md): syntactic acceptance alone does not establish cryptographic validity |
| NEG-03 | Membership of one intended path proves all-path enforcement | [R3-07](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/00920ebc844b4512c3bee81f836066bd3116496e/c1-pql-r3/round-07/README.md): finite abstract counterexamples; no claim about live Bitcoin |
| NEG-04 | 768-bit internal digest implies injective 256-bit root | [R3-08](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/00920ebc844b4512c3bee81f836066bd3116496e/c1-pql-r3/round-08/README.md): cardinality counterexample for syntactic domain; no efficient collision demonstrated |
| NEG-05 | Uncompromised component alone establishes fresh-message forgery | [R3-10](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/a75095c2fe9eb6b34cee1b1a02d153832011207a/c1-pql-r3/round-10/README.md): prior exact-message queries can eliminate freshness in finite model |

No claim of a live exploit, no automatic inference of vulnerability in Bitcoin Core. Preserve historical negative results and link any future correction to the original record.
