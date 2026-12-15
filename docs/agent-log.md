# Agent log

| Date | Tool | Task given | What the agent did | Accepted, edited or rejected | Notes |
|------|------|------------|--------------------|------------------------------|-------|
| 2026-11-30 | Copilot Free | Asked whether Copilot is installed | Said it could not see Copilot in the extensions folder | Rejected | Wrong: the extension page shows it as built-in. Verify agent claims against the source. |
| 2026-12-07 | Copilot | List every file and say what each is for | Listed the files accurately, including the rules file | Accepted | Could not find a References section; the reply needed scrolling |
| 2026-12-07 | Copilot | Improve the README | Replaced the title and added a short description of the repo with links to docs and evidence; said it changed only README.md | accepted with edits | Ran no git commands, as required. Changed the title wording unasked. Summary came after the edit. |
| 2026-12-13 | Copilot (finding, not a test) | n/a | n/a | n/a | Agents in an open folder can read its files, including .env holding keys. Keep secrets out of folders an agent can see, or exclude them. |