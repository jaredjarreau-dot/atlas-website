"""Tell Bing (and the other IndexNow engines: Yandex, Seznam, Naver) which atlas-strategies.co pages changed.

    python3 indexnow_ping.py              # pages changed since the last ping (git), that are in sitemap.xml
    python3 indexnow_ping.py --all        # every page in sitemap.xml
    python3 indexnow_ping.py --dry-run    # show what would be sent; send nothing

Run it after a push to main has gone live. The key is public by design: it's the <key>.txt file at the
site root, which proves we own the site. Google doesn't use IndexNow; Bing does, and Bing feeds ChatGPT
search and Copilot. Last ping is remembered in ~/.atlas/indexnow_state.json (the commit that was live).
"""
import argparse, json, re, subprocess, sys, urllib.error, urllib.request
from pathlib import Path


def http(url, data=None):
    """(status, body) for a GET, or a JSON POST when data is given. Standard library only."""
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None,
                                 headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": "atlas-indexnow/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")

HOST = "atlas-strategies.co"
SITE = f"https://{HOST}"
ROOT = Path(__file__).resolve().parent
STATE = Path.home() / ".atlas" / "indexnow_state.json"
ENDPOINT = "https://api.indexnow.org/indexnow"


def key():
    keys = [p for p in ROOT.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem) and p.read_text().strip() == p.stem]
    if len(keys) != 1:
        sys.exit(f"Expected exactly one IndexNow key file (<32 hex>.txt) in {ROOT}, found {len(keys)}.")
    return keys[0].stem


def sitemap_urls():
    return re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text())


def url_for(path):
    """Repo file -> live URL: index.html is the home page; other .html files keep their path."""
    return f"{SITE}/" if path == "index.html" else f"{SITE}/{path}"


def changed_since(sha):
    out = subprocess.run(["git", "-C", str(ROOT), "diff", "--name-only", f"{sha}..origin/main"],
                         capture_output=True, text=True, check=True).stdout.split()
    return [p for p in out if p.endswith(".html")]


def live_head():
    subprocess.run(["git", "-C", str(ROOT), "fetch", "-q", "origin", "main"], check=True)
    return subprocess.run(["git", "-C", str(ROOT), "rev-parse", "origin/main"],
                          capture_output=True, text=True, check=True).stdout.strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--all", action="store_true", help="send every URL in sitemap.xml")
    ap.add_argument("--dry-run", action="store_true", help="show what would be sent; send nothing")
    a = ap.parse_args()

    k = key()
    in_sitemap = sitemap_urls()
    head = live_head()
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    if a.all or not state.get("last_sha"):
        urls = in_sitemap
        why = "all sitemap pages" + ("" if a.all else " (first run)")
    else:
        urls = [u for u in map(url_for, changed_since(state["last_sha"])) if u in in_sitemap]
        why = f"pages changed since {state['last_sha'][:7]}"
    print(f"IndexNow: {len(urls)} URL(s), {why}")
    for u in urls:
        print("  " + u)
    if not urls or a.dry_run:
        if a.dry_run:
            print("(dry run: nothing sent)")
        return

    code, body = http(f"{SITE}/{k}.txt")
    if code != 200 or body.strip() != k:
        sys.exit(f"Key file isn't live yet ({SITE}/{k}.txt returned {code}). Push to main, wait for Pages, retry.")
    code, body = http(ENDPOINT, {"host": HOST, "key": k, "keyLocation": f"{SITE}/{k}.txt", "urlList": urls})
    print(f"IndexNow response: {code}")
    if code in (200, 202):
        STATE.parent.mkdir(parents=True, exist_ok=True)
        STATE.write_text(json.dumps({"last_sha": head}))
    else:
        sys.exit(body[:300])


if __name__ == "__main__":
    main()
