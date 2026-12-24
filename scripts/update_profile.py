#!/usr/bin/env python3
"""Builds assets/live.svg from the GitHub API (stdlib only).
Runs inside the GitHub Action; with --offline it writes a placeholder."""
import json, os, sys, urllib.request, html
from datetime import datetime, timezone
from collections import Counter

USER = os.environ.get("GH_USER", "Abhay9889")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "live.svg")
MONO = "'JetBrains Mono','SF Mono',Menlo,Consolas,monospace"
PANEL, MINT, AMB, SKY, VIO, ROSE, SLATE, TXT = "#0F1621", "#5EEAD4", "#FBBF24", "#38BDF8", "#A78BFA", "#F472B6", "#8B98A5", "#E6EDF3"
PAL = [MINT, AMB, SKY, VIO, ROSE, "#64748B"]
esc = lambda s: html.escape(str(s), quote=True)

def api(path):
    req = urllib.request.Request("https://api.github.com" + path, headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-bot", **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {})})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)

def ago(iso):
    d = datetime.now(timezone.utc) - datetime.fromisoformat(iso.replace("Z", "+00:00"))
    s = int(d.total_seconds())
    for n, u in ((86400, "d"), (3600, "h"), (60, "m")):
        if s >= n: return f"{s // n}{u} ago"
    return "just now"

def describe(e):
    t, p, repo = e["type"], e.get("payload", {}), e["repo"]["name"].split("/")[-1]
    if t == "PushEvent":
        c = p.get("commits") or []
        return repo, (c[-1]["message"].splitlines()[0] if c else "pushed commits")
    if t == "CreateEvent": return repo, f"created {p.get('ref_type')} {p.get('ref') or ''}".strip()
    if t == "WatchEvent": return repo, "starred a repository"
    if t == "PullRequestEvent": return repo, f"{p.get('action')} a pull request"
    if t == "IssuesEvent": return repo, f"{p.get('action')} an issue"
    if t == "ForkEvent": return repo, "forked a repository"
    return repo, t.replace("Event", "").lower()

def fetch():
    u = api(f"/users/{USER}")
    repos = api(f"/users/{USER}/repos?per_page=100&type=owner&sort=pushed")
    own = [r for r in repos if not r["fork"]]
    langs = Counter(r["language"] for r in own if r["language"])
    ev = [e for e in api(f"/users/{USER}/events/public?per_page=30")][:5]
    return dict(repos=u["public_repos"], followers=u["followers"], stars=sum(r["stargazers_count"] for r in own),
                forks=sum(r["forks_count"] for r in own), langs=langs.most_common(6),
                events=[(*describe(e), ago(e["created_at"])) for e in ev])

def render(d):
    live = d is not None
    d = d or dict(repos="—", followers="—", stars="—", forks="—", langs=[], events=[])
    stamp = datetime.now(timezone.utc).strftime("synced %d %b %Y · %H:%M UTC") if live else "waiting for first sync"
    o = [f'<svg width="1200" height="540" viewBox="0 0 1200 540" xmlns="http://www.w3.org/2000/svg" font-family="{MONO}" role="img" aria-label="Live GitHub telemetry"><title>Live GitHub telemetry</title>',
         '<defs><linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#5EEAD4"/><stop offset="1" stop-color="#FBBF24"/></linearGradient></defs>',
         '<circle cx="8" cy="18" r="5" fill="#5EEAD4"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></circle>',
         f'<text x="24" y="23" font-size="14" fill="{TXT}" letter-spacing="3" font-weight="700">LIVE TELEMETRY</text><text x="1200" y="23" font-size="13" fill="{SLATE}" text-anchor="end">{esc(stamp)}</text>']
    tiles = [("REPOSITORIES", d["repos"], MINT), ("STARS EARNED", d["stars"], AMB), ("FOLLOWERS", d["followers"], SKY), ("FORKS", d["forks"], VIO)]
    for i, (lab, val, col) in enumerate(tiles):
        x = i * 300
        o.append(f'<g opacity="1"><animate attributeName="opacity" from="0" to="1" begin="{0.2+i*.15}s" dur=".6s" fill="freeze"/><rect x="{x}" y="46" width="276" height="112" rx="16" fill="{PANEL}" stroke="#fff" stroke-opacity=".08"/><rect x="{x}" y="46" width="276" height="4" rx="2" fill="{col}"/><text x="{x+24}" y="112" font-size="46" font-weight="800" fill="{TXT}">{esc(val)}</text><text x="{x+24}" y="140" font-size="12" letter-spacing="3" fill="{SLATE}">{lab}</text></g>')
    o.append(f'<rect x="0" y="178" width="1176" height="122" rx="16" fill="{PANEL}" stroke="#fff" stroke-opacity=".08"/><text x="24" y="208" font-size="12" letter-spacing="3" fill="{SLATE}">LANGUAGES  ·  BY REPO COUNT</text>')
    if d["langs"]:
        tot = sum(n for _, n in d["langs"]); x = 24.0; W = 1128
        for i, (name, n) in enumerate(d["langs"]):
            w = W * n / tot
            o.append(f'<rect x="{x:.1f}" y="222" height="14" rx="4" fill="{PAL[i]}" width="{max(w-3,2):.1f}"><animate attributeName="width" from="0" to="{max(w-3,2):.1f}" begin="{.4+i*.12}s" dur=".9s" fill="freeze"/></rect>')
            lx = 24 + (i % 6) * 190
            o.append(f'<circle cx="{lx+5}" cy="266" r="5" fill="{PAL[i]}"/><text x="{lx+18}" y="270" font-size="13" fill="{TXT}">{esc(name)} <tspan fill="{SLATE}">{n/tot*100:.0f}%</tspan></text>')
            x += w
    else:
        o.append(f'<text x="24" y="270" font-size="13" fill="{SLATE}">Run the “Update profile” workflow once to fill this in.</text>')
    o.append(f'<rect x="0" y="320" width="1176" height="206" rx="16" fill="{PANEL}" stroke="#fff" stroke-opacity=".08"/><text x="24" y="350" font-size="12" letter-spacing="3" fill="{SLATE}">RECENT ACTIVITY</text>')
    if d["events"]:
        for i, (repo, msg, when) in enumerate(d["events"]):
            y = 384 + i * 30; msg = msg if len(msg) <= 70 else msg[:67] + "…"
            o.append(f'<g opacity="1"><animate attributeName="opacity" from="0" to="1" begin="{.6+i*.15}s" dur=".5s" fill="freeze"/><circle cx="32" cy="{y-4}" r="4" fill="{PAL[i%5]}"/><text x="48" y="{y}" font-size="14" fill="{MINT}" font-weight="700">{esc(repo[:21])}</text><text x="260" y="{y}" font-size="14" fill="{TXT}">{esc(msg)}</text><text x="1152" y="{y}" font-size="12" fill="{SLATE}" text-anchor="end">{esc(when)}</text></g>')
    else:
        o.append(f'<text x="24" y="390" font-size="13" fill="{SLATE}">Latest commits and events will appear here after the first sync.</text>')
    o.append("</svg>")
    return "".join(o).replace("</title>", '</title><rect width="1200" height="540" rx="16" fill="#080e18"/>')

if __name__ == "__main__":
    data = None
    if "--offline" not in sys.argv:
        try: data = fetch()
        except Exception as ex: print("fetch failed:", ex, file=sys.stderr); sys.exit(1)
    open(OUT, "w", encoding="utf-8").write(render(data))
    print("wrote", os.path.abspath(OUT))

