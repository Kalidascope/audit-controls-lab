# Decision log

| Date | What I did | What surprised me | What I would change |
|------|------------|-------------------|---------------------|
|03/11/2026|tick "Require review from Code Owners later|-------------------|---------------------Marcuss-MacBook-Pro-M3:audit-controls-lab marcusdesouza$ 
| 2026-11-30 | Ran direct push, force push and delete tests against main; all rejected | The force push message listed two rules, not one | Record the date and output at the time of each test |
| 2026-12-07 | Added agent rules file by pull request; caught a stray .DS_Store file in git status and removed it | The mistake was mine, not the agent's | Run git status before every commit; add a .gitignore when a repo is created |
| 2026-12-13 | Built first repo-check script; .env and .venv were staged by mistake before .gitignore was updated | Ignore rules don't apply to files Git already sees; git status caught it before any push | Update .gitignore before creating any file that holds a secret |
| 2026-12-14 | Bought a small prepaid API credit (about £5 cap) with auto-reload off; key stored in ignored .env file | Prepaid credit acts as a spending cap without needing any other control | Set a key expiry and rotate it; keep the key out of any folder an agent can read |
| 2026-12-14 | First model call returned 401 twice because .env still held placeholder text | A "variable is set" check passed even though the value was wrong; checking length and prefix found it | Validate credentials by length and format, not just presence |
| 2026-12-14 | Checked spend after first model call | Balance still showed $5.00; one short call costs far less than a cent | Track token counts in the Usage page or log them in the script, not the rounded balance |