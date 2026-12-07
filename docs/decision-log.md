# Decision log

| Date | What I did | What surprised me | What I would change |
|------|------------|-------------------|---------------------|
|03/11/2026|tick "Require review from Code Owners later|-------------------|---------------------Marcuss-MacBook-Pro-M3:audit-controls-lab marcusdesouza$ 
| 2026-11-30 | Ran direct push, force push and delete tests against main; all rejected | The force push message listed two rules, not one | Record the date and output at the time of each test |
| 2026-12-07 | Added agent rules file by pull request; caught a stray .DS_Store file in git status and removed it | The mistake was mine, not the agent's | Run git status before every commit; add a .gitignore when a repo is created |