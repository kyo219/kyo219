"""Regenerate the auto-managed OSS-contributions section in README.md.

Searches public PRs authored by USER, groups them by external repository,
and rewrites the marker-delimited block in README.md:

  <!-- OSS-CONTRIB:START --> ... <!-- OSS-CONTRIB:END -->

The block is a summary table (one row per repository: star count,
merged/open counts and a "Focus" summary of PR kinds such as
"⚡ perf ×7 · 🐛 fix ×1", classified from PR titles by CATEGORIES)
followed by one collapsible <details> list per repository with every PR.
PRs listed in TITLE_OVERRIDES are shown bold there as highlights.
PRs opened by someone else that USER co-authored (listed in CO_AUTHORED)
are merged into the same table and marked with 🤝.
Closed-unmerged PRs are omitted.

Only the GitHub REST API and the Python standard library are used, so the
script runs as-is inside GitHub Actions with the default GITHUB_TOKEN.
"""

import json
import os
import re
import urllib.parse
import urllib.request

USER = "kyo219"
README = os.path.join(os.path.dirname(__file__), "..", "README.md")
API = "https://api.github.com"
# Hand-written PR titles keyed by "owner/repo#number". The block is
# regenerated from GitHub PR titles, so rewritten titles must live here
# to survive. They replace the fetched title and render in bold.
TITLE_OVERRIDES = {
    "lightgbm-org/LightGBM#7247": (
        "Added LightGBM-MoE to the official external repositories list"
    ),
    "lightgbm-org/LightGBM#7246": (
        "Added native `int8` input support for pre-discretized features"
    ),
    "pyro-ppl/numpyro#2222": (
        "Removed unnecessary deep copies in module sampling and "
        "batch-shape promotion"
    ),
}

# PRs authored by someone else that include USER's work (e.g. credited via a
# "Co-authored-by:" trailer). The author search cannot find these, so they
# are listed by hand as "owner/repo#number"; state and title are fetched.
CO_AUTHORED = [
    "lightgbm-org/LightGBM#7555",
]


def api_get(path, params=None):
    url = f"{API}{path}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req) as res:
        return json.load(res)


def fetch_prs():
    """All public PRs authored by USER, newest first."""
    items, page = [], 1
    while True:
        data = api_get(
            "/search/issues",
            {
                "q": f"author:{USER} type:pr is:public",
                "per_page": 100,
                "page": page,
            },
        )
        items += data["items"]
        if len(items) >= data["total_count"] or not data["items"]:
            return items
        page += 1


def fetch_co_authored():
    """CO_AUTHORED PRs in the same shape as search results."""
    items = []
    for ref in CO_AUTHORED:
        full, number = ref.split("#")
        pr = api_get(f"/repos/{full}/pulls/{number}")
        items.append(
            {
                "repository_url": f"{API}/repos/{full}",
                "number": pr["number"],
                "title": pr["title"],
                "html_url": pr["html_url"],
                "state": pr["state"],
                "pull_request": {"merged_at": pr["merged_at"]},
                "co_author_of": pr["user"]["login"],
            }
        )
    return items


# Focus categories, matched in order against the lowercased PR title.
# A conventional-commit prefix ("perf(util): ...") wins over keywords.
CATEGORIES = [
    ("⚡ perf", ("perf", "speed up", "faster", "avoid", "skip", "drop ",
                 "unnecessary", "allocation", "linear time", "copies",
                 "copying", "vmap", "encode", "memory")),
    ("🐛 fix", ("fix", "bug", "biased", "don't", "incorrect", "keep ")),
    ("✨ feature", ("feat", "add", "support", "introduce", "implement")),
    ("📝 docs", ("doc", "readme", "typo")),
]
OTHER = "🔧 other"


def categorize(title):
    t = title.lower()
    prefix = re.match(r"(\w+)(\(.*?\))?:", t)
    if prefix:
        for label, keys in CATEGORIES:
            if prefix.group(1).startswith(keys[0]):
                return label
    for label, keys in CATEGORIES:
        if any(k in t for k in keys):
            return label
    return OTHER


def focus(prs):
    """'⚡ perf ×7 · 🐛 fix ×1', most frequent first."""
    counts = {}
    for p in prs:
        c = categorize(p["title"])
        counts[c] = counts.get(c, 0) + 1
    order = [label for label, _ in CATEGORIES] + [OTHER]
    ranked = sorted(counts, key=lambda c: (-counts[c], order.index(c)))
    return " · ".join(f"{c} ×{counts[c]}" for c in ranked)


def fetch_stars(full):
    """Star count of a repository, e.g. 17234."""
    return api_get(f"/repos/{full}")["stargazers_count"]


def format_stars(count):
    """Compact star count: 987 -> '987', 17234 -> '17.2k'."""
    if count < 1000:
        return str(count)
    compact = f"{count / 1000:.1f}".rstrip("0").rstrip(".")
    return f"{compact}k"


def build_contributions():
    repos = {}
    for pr in fetch_prs() + fetch_co_authored():
        full = re.sub(r".*/repos/", "", pr["repository_url"])
        owner = full.split("/")[0]
        if owner.lower() == USER.lower():
            continue
        merged = pr.get("pull_request", {}).get("merged_at") is not None
        if not (merged or pr["state"] == "open"):
            continue  # closed without merge
        repos.setdefault(full, []).append(
            {
                "number": pr["number"],
                "title": pr["title"],
                "url": pr["html_url"],
                "merged": merged,
                "co_author_of": pr.get("co_author_of"),
            }
        )

    ranked = sorted(
        repos, key=lambda r: (-sum(p["merged"] for p in repos[r]), r)
    )
    rows = [
        "| Project | ⭐ Stars | PRs | Focus |",
        "|:--|--:|:--|:--|",
    ]
    details = []
    for full in ranked:
        prs = sorted(repos[full], key=lambda p: -p["number"])
        owner, name = full.split("/")
        prs_url = f"https://github.com/{full}/pulls?q=" + urllib.parse.quote(
            f"is:pr author:{USER}"
        )
        own = [p for p in prs if not p["co_author_of"]]
        n_merged = sum(p["merged"] for p in own)
        n_open = len(own) - n_merged
        n_co = len(prs) - len(own)
        counts = []
        if n_merged:
            counts.append(f"✅ {n_merged} merged")
        if n_open:
            counts.append(f"🔄 {n_open} open")
        if n_co:
            counts.append(f"🤝 {n_co} co-authored")

        avatar = (
            f'<img src="https://github.com/{owner}.png?size=40" '
            f'width="20" align="center">'
        )
        rows.append(
            f"| {avatar} [**{name}**](https://github.com/{full}) "
            f"| {format_stars(fetch_stars(full))} "
            f"| [{' · '.join(counts)}]({prs_url}) "
            f"| {focus(prs)} |"
        )

        entries = []
        for p in prs:
            override = TITLE_OVERRIDES.get(f"{full}#{p['number']}")
            title = f"**{override}**" if override else p["title"]
            icon = "✅" if p["merged"] else "🔄"
            entry = f"- {icon} [#{p['number']}]({p['url']}) {title}"
            if p["co_author_of"]:
                entry += f" <sub>🤝 co-authored with [@{p['co_author_of']}](https://github.com/{p['co_author_of']})</sub>"
            entries.append(entry)
        details.append(
            f"<details>\n<summary><b>{name}</b> — {len(prs)} PR{'s' if len(prs) > 1 else ''}</summary>"
            f"\n\n" + "\n".join(entries) + "\n\n</details>"
        )

    legend = "<sub>✅ merged · 🔄 under review · 🤝 co-authored</sub>"
    blocks = ["\n".join(rows), legend, "\n\n".join(details)]
    return "\n\n".join(blocks)


def replace_block(text, marker, content):
    start, end = f"<!-- {marker}:START -->", f"<!-- {marker}:END -->"
    pattern = re.compile(re.escape(start) + ".*?" + re.escape(end), re.DOTALL)
    return pattern.sub(f"{start}\n{content}\n{end}", text)


def main():
    contributions = build_contributions()
    with open(README, encoding="utf-8") as f:
        text = f.read()
    text = replace_block(text, "OSS-CONTRIB", contributions)
    with open(README, "w", encoding="utf-8") as f:
        f.write(text)
    print(contributions)


if __name__ == "__main__":
    main()
