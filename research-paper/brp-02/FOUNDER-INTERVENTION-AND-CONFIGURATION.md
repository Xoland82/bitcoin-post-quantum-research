# BRP-02 — Founder intervention and configuration register
2026-12-10 | public-safe operational record | release blocked.

The three intervention points from the Founder review are preserved in FOUNDER-INTERVENTION-REGISTER.json: rights provenance; patent counsel review; account/admin permissions (GitHub, Zenodo, ORCID/DataCite). General Founder configuration authority is recorded, not treated as copyright ownership or permission from third parties. No actual license, release, filing, appointment or account changes.

## GitHub configuration handoff (not applied)
Observed GET /rulesets returned []; matching tag refs [] and releases []; GET /branches/main/protection returned 403 Resource not accessible by integration. No supported ruleset mutation action in this connector. Owner UI: https://github.com/Xoland82/bitcoin-post-quantum-research/settings/rules . Official docs: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository and https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets .
Proposed tag ruleset BRP-02-release-tag-protection: select tags; include all tags (verify target coverage); restrict creations, updates, deletions; explicitly review bypass actors, use minimum owner-authorized access, avoid automation bypass; start with disabled draft/controlled non-release pattern if necessary, then activate after review. Do not create real release or publish to test. Record configuration and controlled negative test. Existing tag release publication may be possible even with tag rules; tag restrictions are not a complete release gate. Review release writers and Zenodo auto-archive separately. Avoid disrupting existing main-branch research; no main protection changes proposed without impact review.

## Zenodo / DataCite / ORCID
Official: https://help.zenodo.org/docs/vcs/enable-repository/ ; https://help.zenodo.org/docs/vcs/archive-software/vcs-upload/ ; https://help.zenodo.org/docs/deposit/describe-records/licenses/ ; https://support.datacite.org/docs/datacite-and-orcid ; https://support.datacite.org/docs/orcid-auto-update-not-working .
No authenticated provider access available through discovered connector. Direct public website, ORCID and DataCite query retrieval failed; unknown, not evidence of absence. Account holder should confirm repository link and auto-archive status, DataCite auto-update and ORCID creator metadata. Keep draft-only until exact selected file rights, patent disposition and scope approval. No actual DOI or upload to test integration.

## Patent disclosure chronology
PUBLIC-DISCLOSURE-ANCHORS.json preserves commit metadata timestamps as evidence anchors, not independently established first-publication time or patent priority. EPC Art 54/55 and DPMA requirements reviewed; own disclosure can impair novelty; narrow exceptions do not establish applicability. Preserve unpublished invention details confidentially. No filing or patent opinion.

## Evidence retention
DRAFT-GATE-VERIFICATION-RESULT.json preserves the observed run and concrete guard outcome. No private source, screenshots, account tokens or unpublished invention descriptions stored here.
