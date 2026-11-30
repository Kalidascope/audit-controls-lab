# Control-to-evidence map

| Control | What it prevents | Evidence it produces | Where to find it | Tested how | Result | Gaps |
|---------|------------------|----------------------|------------------|------------|--------|------|
| Pull request required before merging | Unreviewed changes reaching main | PR timeline, merge record, rejection message | Pull requests tab; evidence/test1 file | Direct push attempt; normal PR flow | Pass | Zero approvals required, so no independent review of changes |
| Independent approval | Self-approved changes | PR review record | PR page; ruleset page | Configuration review | Not enforced | Solo maintainer, approvals set to 0 |
| Force push and deletion blocked | History rewrite; deletion of main | Ruleset configuration; rejection messages | Settings, Rules, Rulesets; evidence/test2 and test3 files | Force push and delete attempts | Pass | Rejected pushes leave no trace in repo history; audit log detail depends on plan |
| Code owner review | Unreviewed changes to sensitive paths | CODEOWNERS file | .github/CODEOWNERS | Not tested | Not enforced | File exists, but code owner review is not required |
| Two-factor authentication | Account takeover | Account security settings | Personal account settings | Enabled at setup; not independently tested | Enabled | Personal account only; no organisation enforcement or access review evidence |
| Secret scanning and push protection | Credentials committed to the repo | Block message; alerts | Settings, Advanced Security | Not tested: no GitHub-documented test string found | Enabled, not tested | Only catches secret types GitHub recognises; operation unproven |
| Dependabot alerts | Vulnerable dependencies | Alerts tab | Security tab | Enabled; repo has no dependencies to scan | Configured, not proven | Nothing to scan; auto-triage rule not yet reviewed |
| Code scanning | Vulnerable code patterns | Scan results | Security tab | Not tested | Not enabled | Not set up; Copilot Autofix is on but inactive without it |
| Private vulnerability reporting and malware alerts | Unreported vulnerabilities; malicious packages | Reports; alerts | Settings, Advanced Security | Not tested | Not enabled | Available but switched off |