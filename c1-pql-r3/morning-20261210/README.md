# Morning experiment and overnight reconciliation — 2026-12-10

Sources: public pre-experiment revision fb4f4717e945d0a43b3c29a7d607575ca97c813b, R3 roadmap, round-02 and round-03 reports, R2 check.py blob 5191252a21752da012e67c72d5e7915b11e84304 and its SHA-256 manifest. The six-run overnight intensive series reported six completed scheduler runs, four analytical contributions, zero established new experimental validations and zero verified research publications attributable to that series. It synthesized the conditional predicate Accept = reference validity AND commitment binding AND unambiguous witness interpretation AND message/context binding AND policy satisfaction. Both signature families are necessary within that model, not sufficient for acceptance. This is a reported abstract synthesis, not a proof or a consensus implementation. R3-02 and R3-03 were actually present in the repository before these experiments; later overnight R3 runs did not publish round 04. No reconstruction of unavailable individual run artifacts or new experimental claims attributed to those runs.

## Reproduction
Use an isolated offline research environment. From this directory: sha256sum -c SHA256SUMS. The source fixture must match the pinned SHA-256 embedded in experiment.py. Python 3.13.5, OpenSSL 3.5.5 default provider (FIPS module status not established). The original local archive passed its manifest check and check.py Git blob matched the public file. Run the following, from this directory, without Python optimization:

```sh
python experiment.py ../../c1-pql-validation-r2/check.py 04 1 3 > fresh-part1.json
python experiment.py ../../c1-pql-validation-r2/check.py 04 4 6 > fresh-part2.json
python experiment.py ../../c1-pql-validation-r2/check.py 04 7 9 > fresh-part3.json
python experiment.py ../../c1-pql-validation-r2/check.py 04 10 12 > fresh-part4.json
python experiment.py ../../c1-pql-validation-r2/check.py 04 13 15 > fresh-part5.json
python experiment.py ../../c1-pql-validation-r2/check.py 05 > fresh-round05.json
python experiment.py ../../c1-pql-validation-r2/check.py 06 > fresh-round06.json
```

Compare each fresh JSON with its corresponding archived JSON. First monolithic execution attempts exceeded tool time limits and are excluded; successful partitioned commands returned exit code 0. No repeated full independent run, no raw signature vectors retained. Fresh temporary keys per cryptographic invocation; ordinary cleanup is not secure erasure. R2's exact nested valid function is extracted by AST and executed against the imported R2 globals and same-logic OpenSSL verification wrapper. This does not constitute a second independent implementation.

## Results
R3-04: 60 policy/pair cases, 32 allowed and 28 denied, 120 separate successful component verification checks, 20 key encoding checks. 200 counted expectations.
R3-05: 4 positive controls, 24 rejected substituted contexts, 48 separate negative component outcomes and 4 key encoding checks (historical counter name 04_key_encoding). Algorithm-order substitutions are rejected by signature-length guards, not claimed as provider-level algorithm-confusion tests. 80 counted expectations.
R3-06: 11,700 tree-shape/root equivalence comparisons, 15 reference-root comparisons, 11 prior-tag difference comparisons. 11,726 counted expectations. 32 matching tree observations and 4 unsupported prior-size observations are additional classifications, not separate assertions.
Total 12,006 counted expectations, zero observed mismatches across seven completed invocations. Counts are not a security score. Synthetic state, finite tree shapes, no authenticated ledger, no Bitcoin node/consensus, no formal checker, no independent replication.

Next: R3-07 alternate-path enforcement. Preserve R3-02 PARTIAL and all earlier gates. No admission to 51–80.
