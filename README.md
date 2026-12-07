# Audit Controls Lab

This repository documents and tests GitHub repository controls used to protect
the `main` branch and preserve a clear audit trail.

It is a working evidence record rather than an application: the
[`docs/control-evidence-map.md`](docs/control-evidence-map.md) maps controls to
their purpose and test results, [`docs/decision-log.md`](docs/decision-log.md)
records decisions and observations, and [`evidence/`](evidence/) contains
screenshots and terminal output showing whether protections work as intended.

The lab currently verifies protections such as requiring changes to go through
a pull request and blocking force pushes and branch deletion. Because this is a
solo-maintainer repository, the documentation also identifies controls that are
configured but not fully enforced or independently tested.