"""Manually curated items shown at the top of the README.

Some facts cannot be scraped from a public static page: the owner's personal
referral links, and grants only visible on a logged-in account page. They live
in `data/manual.yml` instead of `data/offers.yml` (so the auto ranking table
never mixes verified data with owner-reported numbers), but they are still
probed on every daily scan — a dead referral page should not silently rot.

Rendering writes the `<!-- MANUAL-START/END -->` block; probing returns a
status map that main() records under `state["manual"]` for the changelog.
"""
import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import yaml                                        # noqa: E402
from src import links                              # noqa: E402

START = "<!-- MANUAL-START -->"
END = "<!-- MANUAL-END -->"

HEAD = {
    "zh": "## 🤝 手工补充：邀请返积分与账号实测额度",
    "en": "## 🤝 Manually curated: referral links and account-observed grants",
}
LEAD = {
    "zh": ("以下条目由库主手工维护（无法从公开静态页抓取）。每次每日扫描会探活其中的链接，"
           "失效会在此标 ⚠️；`data/manual.yml` 是唯一数据源。"),
    "en": ("Owner-maintained entries (not scrapeable from public static pages). The daily scan "
           "probes every link here and flags dead ones with ⚠️; `data/manual.yml` is the source."),
}
LABEL = {
    "zh": {"referral": "邀请返积分", "offer": "额度（账号实测）", "invite": "我的邀请链接",
           "verify": "可核查页", "evidence": "证据口径", "stale": "链接失效",
           "unknown": "CI 网络不可达（非死链）", "blocked": "CI 被 WAF 拒（需浏览器）"},
    "en": {"referral": "Referral bonus", "offer": "Grant (account-observed)", "invite": "My invite link",
           "verify": "Verifiable page", "evidence": "Evidence", "stale": "link dead",
           "unknown": "unreachable from CI (not a dead link)", "blocked": "refused by WAF from CI (browser OK)"},
}


def load(root: Path) -> list:
    p = root / "data" / "manual.yml"
    if not p.exists():
        return []
    with open(p, encoding="utf-8") as f:
        return (yaml.safe_load(f) or {}).get("items") or []


def probe(items: list, skip: bool) -> dict:
    """Check verify/invite URLs; attach `_dead` / `_blocked` / `_unknown`.

    Mirrors the ranking table's own link semantics: HTTP 403 is *locked* (the
    page exists but refuses a non-browser client — several CN vendors sit
    behind a WAF that blocks datacentre IPs), a timeout is *unknown*, and only
    an explicit other 4xx/5xx is *dead*.
    """
    status = {}
    for it in items:
        dead = []
        blocked = []
        unknown = []
        if not skip:
            for key in ("verify_url", "invite_url"):
                u = it.get(key) or ""
                if not u.startswith("http"):
                    continue
                code = links.check(u)
                if code is None:
                    unknown.append(f"{key}:{u} (unreachable from CI)")
                elif code == 403:
                    blocked.append(f"{key}:{u} (HTTP 403, needs a browser)")
                elif code >= 400:
                    dead.append(f"{key}:{u} (HTTP {code})")
        it["_dead"] = dead
        it["_blocked"] = blocked
        it["_unknown"] = unknown
        status[it["id"]] = {"dead_links": dead, "blocked_links": blocked,
                            "unknown_links": unknown, "kind": it.get("kind")}
    return status


def section(items: list, generated_on: str, lang: str = "zh") -> str:
    lab = LABEL[lang]
    lines = [
        f"_{generated_on} · [`data/manual.yml`](data/manual.yml)_",
        "",
        LEAD[lang],
        "",
    ]
    for it in items:
        kind = lab.get(it.get("kind"), it.get("kind") or "")
        head = f"**{it.get('provider', it['id'])}** · {kind}"
        if it.get("_dead"):
            head += f" ⚠️ {lab['stale']}"
        lines.append(f"- {head}")
        detail = it.get(f"detail_{lang}") or it.get("detail_zh") or ""
        if detail:
            lines.append(f"    - {detail}")
        invite = it.get("invite_url") or ""
        if invite:
            lines.append(f"    - {lab['invite']}: [{invite}]({invite})")
        verify = it.get("verify_url") or ""
        if verify:
            lines.append(f"    - {lab['verify']}: [{verify}]({verify})")
        ev = it.get("evidence") or ""
        if ev:
            lines.append(f"    - {lab['evidence']}: {ev}")
        for d in it.get("_dead") or []:
            lines.append(f"    - ⚠️ {lab['stale']}: `{d}`")
        for u in it.get("_unknown") or []:
            lines.append(f"    - ℹ️ {lab['unknown']}: `{u}`")
        for b in it.get("_blocked") or []:
            lines.append(f"    - ℹ️ {lab['blocked']}: `{b}`")
    return "\n".join(lines)


def inject(path: Path, body: str) -> None:
    md = path.read_text(encoding="utf-8")
    if START not in md or END not in md:
        print(f"manual markers missing in {path.name}, skipped", file=sys.stderr)
        return
    block = f"{START}\n{body}\n{END}"
    start = md.index(START)
    end = md.index(END) + len(END)
    path.write_text(md[:start] + block + md[end:], encoding="utf-8")


def render(root: Path, generated_on: str, skip_links: bool) -> dict:
    items = load(root)
    status = probe(items, skip_links)
    for lang, name in (("zh", "README.md"), ("en", "README_EN.md")):
        body = "\n".join([HEAD[lang], "", section(items, generated_on, lang)])
        inject(root / name, body)
    return {
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "items": status,
    }
