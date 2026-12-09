"""Write the six most recently pushed repositories into README.md."""
import json
import re
import sys

repos_file, readme_file = sys.argv[1], sys.argv[2]

with open(repos_file, encoding="utf-8") as f:
    repos = json.load(f)

with open(readme_file, encoding="utf-8") as f:
    readme = f.read()

rows = ["| Project | About | Language | Updated |", "|---|---|---|---|"]
picked = [
    r for r in repos
    if not r["fork"] and not r["private"]
    and r["name"].lower() != r["owner"]["login"].lower()
][:6]
for r in picked:
    about = (r["description"] or "-").replace("|", "/")
    rows.append(
        f"| [**{r['name']}**]({r['html_url']}) | {about} "
        f"| {r['language'] or '-'} | {r['pushed_at'][:10]} |"
    )

block = "<!-- REPOS:START -->\n" + "\n".join(rows) + "\n<!-- REPOS:END -->"
new, count = re.subn(
    r"<!-- REPOS:START -->.*?<!-- REPOS:END -->",
    lambda _: block, readme, flags=re.S,
)
if count != 1:
    sys.exit("REPOS markers not found in README")

with open(readme_file, "w", encoding="utf-8") as f:
    f.write(new)
