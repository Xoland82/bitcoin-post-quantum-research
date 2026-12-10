# BRP-02 — Ruleset import handoff
2026-12-10 | templates only, not applied. The two JSON files are based on the documented repository ruleset API structure and GitHub's JSON import mechanism, not exported from a live GitHub ruleset. Actual import compatibility remains to be verified in owner UI. No rule is active merely by committing these files.

Owner: Settings > Rules > Rulesets > New ruleset > Import a ruleset. Import each JSON separately, confirm the target, matching refs, rules and Disabled state. Before activating the tag rule, review the owner-only bypass/recovery path in UI; no broad automation bypass. If no bypass is configured, creation, updates and deletion of matching tags are restricted for all non-bypass actors. Main rule allows ordinary fast-forward pushes, does not require PR or restrict updates. Confirm no automation needs force pushes/deletion. Do not test by damaging main or publishing a tag/release; test safely using a disposable scoped rule if appropriate. Rule import and active readback are separate from enforcement testing. Release/DOI/rights gate remains closed.

Current readback: main protected=false, rulesets=[], tags=[], releases=[]; repository permission object admin=true but branch protection GET 403; dedicated GET /immutable-releases and /rules/branches/main rejected by connector endpoint allowlist. Founder reports immutability enabled; not independently verified. Owner can use local authenticated CLI read-only GET repos/Xoland82/bitcoin-post-quantum-research/immutable-releases and GET repos/Xoland82/bitcoin-post-quantum-research/rulesets. Official immutability endpoint needs Administration read; no token disclosure. No live mutation or escalation performed.

Sources:
https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/managing-rulesets-for-a-repository
https://docs.github.com/en/rest/repos/rules
https://docs.github.com/en/rest/repos/repos#check-if-immutable-releases-are-enabled-for-a-repository
