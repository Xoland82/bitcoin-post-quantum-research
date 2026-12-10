# Owner-only READ-ONLY diagnostics. No token output, no mutation.
$ErrorActionPreference = 'Stop'
$repo = 'Xoland82/bitcoin-post-quantum-research'
if (-not (Get-Command gh -ErrorAction SilentlyContinue)) { throw 'GitHub CLI not found; use GitHub settings UI instead.' }
function Read-GitHubJson([string]$Path) {
    $out = & gh api --method GET $Path
    if ($LASTEXITCODE -ne 0) { throw "GitHub GET failed for $Path" }
    return (($out -join "`n") | ConvertFrom-Json)
}
& gh auth status --hostname github.com
if ($LASTEXITCODE -ne 0) { throw 'Authenticate locally via gh auth login; never disclose a token.' }
$branch = Read-GitHubJson "repos/$repo/branches/main"
$rules = @(Read-GitHubJson "repos/$repo/rulesets")
$tags = @(Read-GitHubJson "repos/$repo/git/matching-refs/tags/")
$releases = @(Read-GitHubJson "repos/$repo/releases?per_page=100")
$classic = 'UNKNOWN'
try { $null = Read-GitHubJson "repos/$repo/branches/main/protection"; $classic = 'READ_OK' } catch { $classic = 'READ_BLOCKED_OR_NOT_CONFIGURED' }
[ordered]@{
  repository = $repo; main_sha = $branch.commit.sha; main_protected = $branch.protected
  rulesets = @($rules | Where-Object { $_ -ne $null } | Select-Object id,name,target,enforcement)
  tag_count_first_page = @($tags | Where-Object { $_ -ne $null }).Count
  release_count_first_page = @($releases | Where-Object { $_ -ne $null }).Count
  classic_protection_detail = $classic
} | ConvertTo-Json -Depth 6
