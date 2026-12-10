# C1-PQL R5 — interdisciplinary mathematics, physics and computational research

2026-12-10 | Planning baseline 74cdad5130bcecc2e7b3f64f1e251340ca007fdd | 30 additional work packages | PLANNED, NOT EXECUTED.

Follow-on to [R3](C1-PQL-R3-ROADMAP.md) and [R4](C1-PQL-R4-ROADMAP.md). Distinct IDs C1-R5-01 through C1-R5-30. Reconcile predecessor reports and open gates before dependent work. R5 is exploratory research, not a Bitcoin consensus proposal or a claim that astronomy or astrology confers cryptographic security. No automatic admission to the separately conditional series 51–80.

## Scientific boundaries

Distinguish mathematical deduction, established physical models, astronomical measurements, symbolic astrological conventions, empirical hypotheses and analogies. Astrological effects are not established physical laws; a computable celestial configuration does not demonstrate a causal effect. Test falsifiable non-personal hypotheses using public astronomical or synthetic data, preregistered null models, controls and transparent negative results. No natal profiling, personal data, individual scoring, trading predictions or live financial decisions. Public ephemerides and predictable time signals must never be treated as secret key entropy. Do not feed astrological variables into any actual cryptographic authorization, production protocol, wallet or security decision. Synthetic negative controls can examine why such dependence is inappropriate. Physical or astronomical analogy alone cannot establish a mathematical theorem, cryptographic bound or implementation equivalence.

## Primary source starting points

Source locators retrieved by public search on 2026-12-10; not a completed normative or full-paper review. Revalidate exact versions and applicability before each round:
- NASA/JPL Horizons manual: https://ssd.jpl.nasa.gov/horizons/manual.html ; API documentation https://ssd-api.jpl.nasa.gov/doc/horizons.html .
- BIPM time metrology: https://www.bipm.org/en/time-metrology ; USNO TT: https://aa.usno.navy.mil/faq/TT .
- NIST FIPS 204 and 205: https://csrc.nist.gov/pubs/fips/204/final ; https://csrc.nist.gov/pubs/fips/205/final ; NIST entropy-source recommendations https://csrc.nist.gov/pubs/sp/800/90/b/final .
- Carlson, S. (1985), A double-blind test of astrology, Nature 318, 419–425: https://www.nature.com/articles/318419a0 ; review methodology, limitations and subsequent evidence, not proof by citation.

## Research rounds

| ID | Topic | Required deliverable |
|---|---|---|
| C1-R5-01 | Mathematical/physical claim map | Reconcile R3/R4 results; classify theorem, physical model, empirical hypothesis and analogy; register falsifiers. |
| C1-R5-02 | Number theory and algebra | Map finite rings, modular arithmetic and lattice algebra to the exact ML-DSA scope; execute small arithmetic reference vectors. |
| C1-R5-03 | Geometry and lattices | Compute synthetic low-dimensional lattice norms and basis transformations; distinguish toy geometry from security of standardized parameters. |
| C1-R5-04 | Combinatorics and symmetry | Enumerate access structures and symmetry classes; verify invariants under explicitly allowed permutations. |
| C1-R5-05 | Information theory | Distinguish entropy, min-entropy, public information and conditional uncertainty; calculate finite synthetic examples. |
| C1-R5-06 | Quantum states and measurement | Simulate small normalized state vectors and measurement distributions; verify numerical error bounds and distinguish simulation from hardware. |
| C1-R5-07 | Quantum search | Implement small synthetic amplitude-amplification examples; compare query counts with classical baselines, not real-key attacks. |
| C1-R5-08 | Quantum collision models | Compare collision and preimage query assumptions, memory and resource requirements; no concrete strength extrapolation from toy simulations. |
| C1-R5-09 | Post-quantum signature mathematics | Reconcile ML-DSA and SLH-DSA construction assumptions with current NIST standards; bounded offline conformance where available. |
| C1-R5-10 | Physical randomness | Compare physical entropy-source assumptions, noise and deterministic generation; distinguish sampled randomness from measured conditional entropy. |
| C1-R5-11 | Thermodynamics of computation | Derive Landauer-limit model and units, compare with measured energy only if available; no identification with actual mining cost. |
| C1-R5-12 | Energy and compute envelope | Measure available offline synthetic verifier CPU/time and memory; energy only with qualified telemetry; report uncertainty. |
| C1-R5-13 | Orbital mechanics | Implement a small two-body model; verify conservation and integration error; no unmodeled force or cryptographic inference. |
| C1-R5-14 | Astronomical ephemerides | Use versioned JPL data or documented offline fixtures; record frame, epoch, units and model limits; compare independently available vectors. |
| C1-R5-15 | Time scales and clock provenance | Model UTC/TAI/TT conversions and explicit leap-second fixtures; distinguish physical time from Bitcoin consensus time. |
| C1-R5-16 | Relativity and synchronization | Examine clock offsets and light-travel-time models using declared assumptions; test synthetic timestamp order and uncertainty. |
| C1-R5-17 | Periodic systems | Analyze orbital and synthetic time-series frequencies, aliasing and sampling; compare known-frequency fixtures. |
| C1-R5-18 | Astrological geometry as hypothesis encoding | Define symbolic longitude sectors/aspects on synthetic or public astronomical data; distinguish conventions from physical mechanisms. |
| C1-R5-19 | Astrological claims and evidence review | Review primary studies, including Carlson 1985 and relevant critiques/replications; specify falsifiable non-personal hypotheses and limitations. |
| C1-R5-20 | Pre-registered null models | Specify permutation/surrogate tests, holdout periods, effect sizes and multiplicity correction before inspecting outcomes. |
| C1-R5-21 | Spurious correlation controls | Execute synthetic unrelated periodic series tests; quantify false positives under declared nulls and leakage controls. |
| C1-R5-22 | Astronomical timing vs cryptographic entropy | Demonstrate predictability of deterministic public features; reject their use as secret seeds or security evidence; no live keys. |
| C1-R5-23 | Cross-domain causal inference | Compare correlation, temporal precedence, confounding and causal evidence; no claims about people or investment signals. |
| C1-R5-24 | Numerical robustness | Test floating-point, precision, units, angle wraparound and time conversion; use exact integer arithmetic for consensus-facing fixtures. |
| C1-R5-25 | Deterministic cross-language code | Compare available Python/C/Rust/JavaScript implementations on fixed math and physics vectors; disclose common authorship and missing runtimes. |
| C1-R5-26 | Code and formal proof | Express selected exact invariants in an available proof assistant or manual specification; label absent checker as blocker. |
| C1-R5-27 | Integrated synthetic model | Compose typed time/context and authorization interfaces; test that external physical/astrological inputs cannot bypass cryptographic policy. |
| C1-R5-28 | Reproducibility and sensitivity | Pin sources and executable artifacts, rerun with changed numerical settings and document uncertainty and counterexamples. |
| C1-R5-29 | Independent review and relevance gate | Review actual external evidence if available; retain only demonstrated Bitcoin relevance; quarantine unsupported cross-domain claims. |
| C1-R5-30 | Scientific determination | Conclude claim by claim: supported, conditional, partial, blocked, rejected or indeterminate; publish negative findings and open gates. |

## Evidence and publication

Before every run read current public HEAD, relevant predecessor artifacts and source revisions. For each round record question, hypotheses, scope, physical units, equations, assumptions, reference versions, exact executable code where applicable, actual commands, tool versions, expected and observed outcomes, hashes, uncertainty, limitations, counterexamples and disposition. Use finite synthetic fixtures or authorized public reference data; no installation, external target testing, real funds, real wallets, live network transactions, deployment or new consensus implementation without separate applicable authorization. No fabricated results, no new licensing grant. A model simulation is not an observed physical experiment; same-author code agreement is not independent replication. Missing tool or data = explicit blocker. Publish additive, Bitcoin-relevant reports in c1-pql-r5/round-NN/README.md and verified artifacts only; clearly label methodological side studies as such and do not promote unsupported claims. Preserve historical evidence. All 30 rounds OPEN. No deployment, security improvement or independent scientific endorsement established.
