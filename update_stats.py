import os
import json
import urllib.request

username = os.environ["GH_USERNAME"]
token = os.environ["GITHUB_TOKEN"]

def github_api(url):
    request = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json"
        }
    )
    with urllib.request.urlopen(request) as response:
        return json.loads(response.read())

user = github_api(f"https://api.github.com/users/{username}")
repos = github_api(
    f"https://api.github.com/users/{username}/repos?per_page=100"
)

stars = sum(repo["stargazers_count"] for repo in repos)

languages = {}
for repo in repos:
    if not repo["fork"]:
        data = github_api(repo["languages_url"])
        for lang, amount in data.items():
            languages[lang] = languages.get(lang, 0) + amount

readme = open("README.md", encoding="utf-8").read()

stats = f"""
| Statistics | Total |
|:---|---:|
| 📦 Repositories | {user['public_repos']} |
| ⭐ Stars | {stars} |
| 👥 Followers | {user['followers']} |
| 💻 Languages | {len(languages)} |
"""

chart = ""
if languages:
    chart = "```mermaid\npie showData\n"
    chart += '    title "My Programming Languages"\n'
    for lang, amount in sorted(
        languages.items(), key=lambda x: x[1], reverse=True
    ):
        chart += f'    "{lang}" : {amount}\n'
    chart += "```"

def replace_section(content, start, end, new):
    before, rest = content.split(start, 1)
    _, after = rest.split(end, 1)
    return before + start + "\n" + new + "\n" + end + after

readme = replace_section(
    readme, "<!-- STATS:START -->", "<!-- STATS:END -->", stats
)

readme = replace_section(
    readme, "<!-- LANGUAGES:START -->",
    "<!-- LANGUAGES:END -->", chart
)

with open("README.md", "w", encoding="utf-8") as file:
    file.write(readme)
