# BRP-03 — Reproducibility and public publication review

2026-12-10 | exact baseline 87142e359024192a500531227c0b0ee670598f96 | public Bitcoin research only.

## Observations

The existing Publication quality workflow passed for this baseline (48642264676); CodeQL (48642268164) and Pages (48642261384) also passed. Its existing steps inspect publication metadata, navigation, scoped license hashes and historical integrity. They do not execute the two S1 JavaScript experiments. Earlier S1 reports record an isolated ECMAScript tool execution rather than a Node CLI replay. No independent reproduction is established. The Atom feed had not been updated for S1-01, S1-02 or the actual scoped license grant; its older licensing-intent entry is historical and must not be rewritten into a current claim.

## Changes

- Extend the existing workflow, not a parallel CI system. Run the fixed, reviewed S1-01/02 scripts only on main using the already installed Node runtime, checking exact Git blob identity for both scripts and reference JSON before execution. Compare full parsed JSON objects, including negative findings and first counterexamples. Record actual Node version and SHA-256 for each input/output reference. No new dependencies, no new action, no token passed to child, no shell, 15-second per-process timeout, bounded output. The code review and fixed allowlist are necessary; the process limits and reduced environment are NOT network isolation or an OS sandbox. GitHub-hosted CI is not independent replication. Future rounds require a separately reviewed allowlist update; no dynamic execution of arbitrary repository or contributor code.
- Three data-only controls per experiment: changed source bytes, differing valid JSON, malformed JSON. No mutated source execution. Actual CI outcome remains separate until the new exact-SHA workflow is observed. No claimed new research round.
- Add pinned S1 and scoped-license events to the Atom feed; preserve the historical intent entry. Link the review and replay instructions through the research index and reproducibility register. No tracking.
- Keep the existing limited grant and formal release gate unchanged. No private EVELIQ source, correspondence or data accessed or published. Do not treat this public scope check as a complete private-origin audit.

## Sources and next gates

Official sources observed 2026-12-10: [Node child process API](https://nodejs.org/api/child_process.html) (direct execution, timeout, buffer limits); [GitHub secure use](https://docs.github.com/en/actions/reference/security/secure-use) (pinned actions and untrusted input); [Google Scholar inclusion](https://scholar.google.com/intl/en/scholar/inclusion.html) (separate scholarly item, visible abstract and bibliographic identity); [GitHub topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics). A direct public website/feed retrieval attempt via web research interface was unavailable; prior Pages success is not a live HTTP or indexing check. No Scholar author tags added without verified authorship/editorial review. Repository topics and About URL remain unset at inspection, and available connector lacks a metadata-write action. Actual traffic unknown. Prioritize a verified human-reviewed, citable report, a reproducible exact-SHA replay, external scientific critique and scoped rights admission; not a new marketing or legal release. No claim of indexing, novel Bitcoin security gain, or legal certification.
