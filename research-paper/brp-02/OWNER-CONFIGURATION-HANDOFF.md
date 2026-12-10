# BRP-02 — Owner configuration handoff (no live apply)
2026-12-10 | public research repository only | Founder authorized configuration; rights clearance remains 0/171.
Observed: main protected=false, rulesets=[], tag refs=[], releases=[]; administrative branch-protection GET returned 403 Resource not accessible by integration. Available GitHub connector cannot mutate tags, releases or rulesets. No workaround via CI credentials, broad token, or privilege escalation.

## Safe sequence
1. Owner opens Settings > Rules > Rulesets. Create tag rule BRP-02-release-tag-protection with all tags, restrict creation/update/deletion, block force pushes; select Disabled initially. Review bypass actors and choose minimal owner-authorized recovery path; no research automation bypass. Verify rule scope and then activate. Test via isolated non-release tag pattern and approved non-bypass actor; do not create an actual release or invoke Zenodo. Tag restrictions alone do not prevent publication on existing tags.
2. Create main history protection rule targeting only main. Restrict deletions and block force pushes. Leave normal fast-forward pushes permitted while ongoing research uses them; do not enable restrict updates, require PR/status checks/signed commits until migration tested. Review recovery/bypass. Read back config and verify protected state. Test denial in disposable branch/ruleset, not a destructive action against main.
3. Settings > General > Releases: consider Enable release immutability before first approved publication. No existing release observed. Attach all approved assets before publish; immutability protects published release assets/tag, not legal clearance. Verify setting as owner.
4. Save draft release text (not Publish) if desired. Candidate tag and title in RELEASE-CANDIDATE-DRAFT.json; no approved target. Do not choose moving main or create tag until exact cleared tree has been selected. GitHub auto source ZIP/TAR covers full tagged tree; attachments do not narrow it. Zenodo integration may archive published releases and default license to CC BY 4.0; do not use prerelease as a safety barrier. Confirm actual provider settings and curate independent mixed-license deposit if necessary. No publication/DOI until rights and disclosure review and explicit exact-scope decision.
5. Owner can use read-only gh commands in locally authenticated session; never send token or gh auth token output. For full classic protection GET, use repository Administration read. Ruleset writes need Administration write. Do not enlarge connected app permissions merely to eliminate the 403; owner UI is preferred.
6. Verify public tag ref SHA, annotated tag dereference, release draft/published state, assets and hashes, provider record and DOI only after an authorized action. Preserve original evidence. No successful effect inferred from API success.
7. Unresolved: per-file human and third-party rights, private provenance Round03, patent/FTO/counsel, final attribution, Zenodo/ORCID/DataCite account readback, mixed license, independent scientific replication, 2500-model exact identity. No claim these are closed. Existing scheduled research unchanged.

## Official sources
https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository
https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets
https://docs.github.com/en/rest/repos/rules
https://docs.github.com/en/rest/branches/branch-protection
https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository
https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases
https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/establish-provenance-and-integrity/prevent-release-changes
https://help.zenodo.org/docs/deposit/describe-records/licenses/
