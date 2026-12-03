import json
import os
import sys
import urllib.request

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)
import generate_assets  # noqa: E402

QUERY = """
query {
  user(login: "VanemKrAu") {
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes {
        name
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
            }
          }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
            date
          }
        }
      }
    }
  }
}
"""


def main():
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        raise RuntimeError("Missing GITHUB_TOKEN")

    payload = json.dumps({"query": QUERY}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "VanemKrAu-Telemetry-Bot",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = resp.read().decode("utf-8")

    tmp_json = os.path.join(SCRIPT_DIR, "_stats_cache.json")
    with open(tmp_json, "w", encoding="utf-8") as f:
        f.write(data)
    try:
        stats = generate_assets.parse_stats(tmp_json)
        for theme in ("dark", "light"):
            with open(os.path.join(generate_assets.OUT_DIR, f"hero-{theme}.svg"), "w", encoding="utf-8") as f:
                f.write(generate_assets.build_hero(theme))
            with open(os.path.join(generate_assets.OUT_DIR, f"card-calc-{theme}.svg"), "w", encoding="utf-8") as f:
                f.write(generate_assets.build_project_calc(theme, stats["calc_stars"]))
            with open(os.path.join(generate_assets.OUT_DIR, f"card-watermark-{theme}.svg"), "w", encoding="utf-8") as f:
                f.write(generate_assets.build_project_watermark(theme, stats["wm_stars"]))
            with open(os.path.join(generate_assets.OUT_DIR, f"stack-{theme}.svg"), "w", encoding="utf-8") as f:
                f.write(generate_assets.build_stack_badges(theme))
            with open(os.path.join(generate_assets.OUT_DIR, f"stats-{theme}.svg"), "w", encoding="utf-8") as f:
                f.write(generate_assets.build_stats_strip(theme, stats))
            with open(os.path.join(generate_assets.OUT_DIR, f"lang-{theme}.svg"), "w", encoding="utf-8") as f:
                f.write(generate_assets.build_lang_panel(theme, stats["languages"]))
            with open(os.path.join(generate_assets.OUT_DIR, f"contrib-{theme}.svg"), "w", encoding="utf-8") as f:
                f.write(generate_assets.build_contrib_panel(theme, stats["weeks"], stats["date_start"], stats["date_end"]))
        generate_assets.update_readme_telemetry(stats)
    finally:
        if os.path.exists(tmp_json):
            os.remove(tmp_json)
    print("Telemetry SVGs and README updated cleanly.")


if __name__ == "__main__":
    main()
