import os
import requests

repo = "Kalidascope/audit-controls-lab"
token = os.environ.get("GITHUB_TOKEN")

headers = {"Accept": "application/vnd.github+json"}
if token:
    headers["Authorization"] = "Bearer " + token

info = requests.get("https://api.github.com/repos/" + repo, headers=headers, timeout=30)
print("Repo request status:", info.status_code)
data = info.json()
print("Name:", data.get("full_name"))
print("Default branch:", data.get("default_branch"))
print("Private:", data.get("private"))

rules = requests.get(
    "https://api.github.com/repos/" + repo + "/rules/branches/main",
    headers=headers,
    timeout=30,
)
print("Rules request status:", rules.status_code)
if rules.status_code == 200:
    for rule in rules.json():
        print("Rule on main:", rule.get("type"))
else:
    print("Could not read rules with this token")