# DOI publication workflow — preparation, not a released record
2026-12-10 | Public repository only | PREPARED / RELEASE BLOCKED | baseline b617c50408d111cbc129e227dd54af78db666fab.

## Configuration observations
Maintainer-provided screenshots on 2026-12-10 show the public Bitcoin repository enabled in Zenodo with a successful sync message (reload requested), and DataCite Profiles showing Link Works to ORCID and ORCID Auto-Update enabled for the already public ORCID iD https://orcid.org/0009-0004-7754-2251. Account state not independently queried; actual release ingestion, DOI minting, metadata delivery and ORCID write effect not observed. No credentials or screenshots retained here.

## Metadata
Existing CFF 1.2.0 and named contributor retained. Root .zenodo.json uses the named human contributor as creator candidate, the project label and AI assistance in description; it is not a final manuscript author list or sole-authorship claim. Exact archive-specific attribution and rights must be reviewed before release. No fabricated version, publication date, DOI, funder, institutional affiliation or license. Zenodo gives .zenodo.json precedence over CFF. The latter remains for GitHub citation. The root JSON is a metadata draft; a missing license is NOT a reliable publication block: Zenodo may apply a default license. No release may be published until approval. Do not treat metadata or the checker's successful draft check as release readiness.

## Release plan and gates
1. Continue publishing safe Bitcoin-only findings, research requests and solutions additively on main as already authorized; never convert plans into results. Select a meaningful immutable milestone (first candidate: a scoped archive of existing bounded research and open obligations, not a quantum-safe Bitcoin release); use a unique proposed version tag, finalize only after review.
2. Review exact intended archive tree, provenance/rights of all code, reports, references and third-party material, personal data and secrets, archive content, attribution, actual evidence, limitations and manifest hashes. A full rights/secret scan is not performed by this preparation. Do not archive the whole repository if any rights or disclosure uncertainty remains. Prepare an independently scoped deposit instead if needed.
3. Maintainer explicitly chooses license(s) for code and text/data and approves archive scope, creator attribution, exact commit and tag. Zenodo's required license/default CC BY 4.0 must not accidentally grant rights. No license selection or grant by this change. Record approved terms and update metadata and preflight with the actual scoped approval; no fabricated DOI. See PUBLICATION-RELEASE-GATE.json.
4. Existing Publication quality workflow runs a read-only metadata consistency check and negative controls alongside historical integrity checks. Run `python3 tools/check-release-metadata.py --release-ready`: current expected exit 2 (BLOCKED). The checker is an advisory prerequisite, not a provider-side restriction; manual GitHub publication can bypass it. No release-writing workflow or credentials configured. A future automatic publication job requires explicit approval for exact scope and rights, least privilege and verified preflight; never publish merely because CI passes.
5. After the gate is satisfied, create a reviewed GitHub release for the exact approved commit/tag. Zenodo should ingest the release automatically if the integration is effective. Observe actual archival status, release/record association, downloadable files and hashes, title, creator ORCID, license and version DOI. Never invent DOI. If it fails, do not blindly retry or create duplicate DOI records.
6. Verify public DOI resolution and DataCite metadata (creator nameIdentifier, findable status, version, rights, related identifiers), then check the ORCID work and its source. Auto-Update applies to qualifying DOI records after enablement; it is not peer review. If not delivered, record exact blocker and use official troubleshooting rather than changing credentials. Append verified identifiers to citation and website only after receipt. Distinguish concept DOI vs version DOI; use exact artifact version for reproducibility.
7. Later releases: meaningful validated milestones and clearly labelled negative/partial research packages; no release per automated run. Continue GitHub publication of all safe relevant results and plans; DOI archive is a versioned subset/milestone, not a completion claim.

## Official sources — checked 2026-12-10
- https://help.zenodo.org/docs/vcs/enable-repository/ (release ingestion)
- https://help.zenodo.org/docs/vcs/describe-software/zenodo-json/ and https://developers.zenodo.org/ (metadata and precedence; indexed official text; direct help page access failed on follow-up)
- https://help.zenodo.org/docs/deposit/describe-records/licenses/ (required rights field/default)
- https://support.datacite.org/docs/datacite-and-orcid and https://support.datacite.org/docs/orcid-auto-update-not-working (creator ORCID, findable DOI, trigger and permissions)

No account actions, license grants, release/tag, DOI, external submission, API calls to ORCID or new research results by this commit.


## Technical ORCID connection determination — 2026-12-12

Founder explicitly authorizes autonomous eligible ORCID works publication, updates and duplicate cleanup. This authorization is not a provider-issued OAuth token, a Member API entitlement, or a verified session. The historical screenshots described above indicate Zenodo repository enablement and DataCite Auto-Update enabled, not current live account state or observed delivery. The current public repository's .zenodo.json contains the intended creator ORCID iD. The current release gate remains PENDING_RIGHTS_AND_RELEASE_REVIEW, no DOI or formal release approved. Direct public ORCID profile/works retrieval and browser session access were unavailable in this review; no ORCID-specific writable connector was found. No profile mutation or new credential was performed.

### Supported integration paths
1. Existing GitHub → Zenodo → DataCite → ORCID: verify logged-in Zenodo repository enablement and DataCite profile Auto-Update/ORCID trusted-party permissions. GitHub commits alone do not trigger this chain; Zenodo ingests qualifying releases. The archive must pass exact-scope rights/attribution, commit, tag and formal-release review before publication. Verify actual archive, version DOI, findable DataCite metadata with the intended creator ORCID and ORCID public work/source after the trigger. Avoid duplicate deposit or blind retries. No general rights grant, spending or release implied by ORCID authorization.
2. Direct ORCID integration: Public API does not provide works write capability. Member API requires eligible organization/client registration and researcher OAuth authorization with /activities/update; store credentials/tokens only in an authorized private secret store, never in the public research repository. A client can update/delete only entries it created; it cannot remove manually entered or other-source works through this API. Use qualified sandbox controls and then a separately verified production capability. No membership purchase or registration claimed.
3. Existing non-DOI works and manually imported duplicates: use the authenticated record-holder interface or an authorized browser execution environment. Compare current work identifiers, sources, roles and visibility; preserve richer provenance; group equivalent versions or remove only confirmed redundant entries, then read back the current record. Import only missing eligible candidates from the incremental bibliography. Do not upload the entire historical catalog blindly. Browser authorization and session availability must be verified; no credential disclosure or automation bypass.

### Acceptance gates
- Identity and live trusted-party permissions observed; correct account, least privilege and source-specific authority.
- Existing works reconciled against current profile, duplicates resolved without loss of unique metadata, missing eligible works visible after import.
- First legitimately approved archive has verified DOI, creator ORCID and automatic ORCID work appearance (source and identifiers recorded). Without this observed end-to-end effect, automatic delivery remains UNVERIFIED.
- Subsequent eligible GitHub research findings remain published under existing standing authorization. Eligible DOI milestones may use the established delivery path only after the release/rights gate is satisfied. Do not create a release for every report or claim an ORCID profile change from a GitHub commit. No new paid membership, license, DOI, tag or release authorized by this determination.

Official sources checked 2026-12-12:
- https://info.orcid.org/documentation/api-tutorials/api-tutorial-add-and-update-data-on-an-orcid-record/
- https://info.orcid.org/ufaqs/how-do-i-update-an-item-using-the-api/ ; https://info.orcid.org/ufaqs/how-do-i-delete-an-item-using-the-orcid-api/
- https://support.orcid.org/hc/en-us/articles/360006973893-Trusted-organizations
- https://support.datacite.org/docs/how-can-i-automatically-link-my-works-with-a-datacite-doi-to-my-orcid-id
- https://support.datacite.org/docs/orcid-auto-update-not-working
- https://help.zenodo.org/docs/vcs/enable-repository/

Disposition: EXISTING PROVIDER PATH REUSE / DIRECT WRITE NOT ESTABLISHED / E2E DELIVERY UNVERIFIED. Next executable step: authenticated owner-browser reconciliation and confirmation of DataCite Auto-Update; then exact archive rights/release review if the DOI path is needed. No research experiment or completed integration claimed.
