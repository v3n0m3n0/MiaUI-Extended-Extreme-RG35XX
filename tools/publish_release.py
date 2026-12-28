#!/usr/bin/env python3
"""Publishes v3n0m3n0/MiaUI-Extended-Extreme-RG35XX and its v<ver> GitHub Release.

Uses git credentials dynamically at runtime (never persisted on disk or printed).
"""
import argparse
import hashlib
import json
import pathlib
import subprocess
import sys
import urllib.error
import urllib.request

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
OWNER = "v3n0m3n0"
REPO = "MiaUI-Extended-Extreme-RG35XX"


def read_version() -> str:
    return (REPO_ROOT / "version.txt").read_text(encoding="utf-8").strip()


def redact(text: str, token: str) -> str:
    return text.replace(token, "<REDACTED>") if token else text


def get_git_token() -> str:
    p = subprocess.Popen(
        ["git", "credential", "fill"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    out, _ = p.communicate(input="protocol=https\nhost=github.com\n")
    for line in out.splitlines():
        if line.startswith("password="):
            return line[9:]
    raise RuntimeError("Could not retrieve GitHub token from git credentials")


def api_json(url: str, token: str, method: str = "GET", payload: dict | None = None) -> dict:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "User-Agent": f"{REPO}-Publisher",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = resp.read().decode("utf-8")
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        body = redact(e.read().decode("utf-8", errors="replace"), token)
        raise RuntimeError(f"GitHub API {method} {url} failed ({e.code}): {body}") from e


def ensure_repo(token: str) -> str:
    url = f"https://api.github.com/repos/{OWNER}/{REPO}"
    try:
        info = api_json(url, token)
        print(f"[OK] Repo exists: {info['html_url']}")
        return info["clone_url"]
    except RuntimeError as e:
        if "(404)" not in str(e):
            raise
    info = api_json(
        "https://api.github.com/user/repos",
        token,
        method="POST",
        payload={
            "name": REPO,
            "description": "MiaUI Extended Extreme for Anbernic RG35XX (OG) — All-in-One CFW Image & Update Pack based on MiaUI v3.0.0/v3.0.2 with Extreme KERNEL, 20 Cores (PSP, Sega Saturn, N64, Dreamcast, PSX, Arcade), Shaders, Overlays & Web Manager.",
            "private": False,
            "has_issues": True,
            "has_wiki": False,
        },
    )
    print(f"[OK] Created public repo: {info['html_url']}")
    return info["clone_url"]


def upload_asset(upload_url_template: str, asset_path: pathlib.Path, token: str) -> None:
    upload_base = upload_url_template.split("{", 1)[0]
    url = f"{upload_base}?name={asset_path.name}"
    ctype = "application/octet-stream"
    if asset_path.name.endswith(".md") or asset_path.name.endswith(".txt"):
        ctype = "text/plain; charset=utf-8"
    elif asset_path.name.endswith(".zip"):
        ctype = "application/zip"
    elif asset_path.name.endswith(".gz"):
        ctype = "application/gzip"

    raw = asset_path.read_bytes()
    req = urllib.request.Request(
        url,
        data=raw,
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "User-Agent": f"{REPO}-Publisher",
            "Content-Type": ctype,
            "Content-Length": str(len(raw)),
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=600) as resp:
            info = json.loads(resp.read().decode("utf-8"))
            print(f"[OK] Uploaded {info['name']} ({info['size']} B)")
    except urllib.error.HTTPError as e:
        body = redact(e.read().decode("utf-8", errors="replace"), token)
        raise RuntimeError(f"Asset upload {asset_path.name} failed ({e.code}): {body}") from e


def verify_sums(release_dir: pathlib.Path, assets: list[pathlib.Path]) -> None:
    sums_text = (release_dir / "SHA256SUMS.txt").read_text(encoding="utf-8")
    parsed = dict((line.split("  ", 1)[1], line.split("  ", 1)[0]) for line in sums_text.splitlines() if line.strip())
    for a in assets:
        if a.name == "SHA256SUMS.txt":
            continue
        actual = hashlib.sha256(a.read_bytes()).hexdigest()
        if parsed.get(a.name) != actual:
            raise RuntimeError(f"SHA-256 mismatch for {a.name}: {actual} != {parsed.get(a.name)}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Create GitHub repo and publish MiaUI Extended Extreme release.")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    ver = read_version()
    tag = f"v{ver}"
    release_dir = REPO_ROOT / "release"
    assets = sorted(p for p in release_dir.iterdir() if p.is_file())
    verify_sums(release_dir, assets)
    print(f"Release {tag} staged assets: {[a.name for a in assets]}")
    if args.dry_run:
        return 0

    token = get_git_token()
    clone_url = ensure_repo(token)

    # Push main and tag
    auth_url = clone_url.replace("https://", f"https://x-access-token:{token}@")
    subprocess.run(["git", "-C", str(REPO_ROOT), "remote", "remove", "origin"], check=False, stderr=subprocess.DEVNULL)
    subprocess.run(["git", "-C", str(REPO_ROOT), "remote", "add", "origin", clone_url], check=True)
    for ref in ("main", tag):
        res = subprocess.run(["git", "-C", str(REPO_ROOT), "push", "-u", auth_url, ref], capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"git push {ref} failed: {redact(res.stderr, token)}")
        print(f"[OK] Pushed {ref}")

    # Create or replace release
    rel_notes = (REPO_ROOT / "RELEASE_NOTES.md").read_text(encoding="utf-8")
    rel_api = f"https://api.github.com/repos/{OWNER}/{REPO}/releases"
    try:
        existing = api_json(f"{rel_api}/tags/{tag}", token)
        api_json(f"{rel_api}/{existing['id']}", token, method="DELETE")
        print(f"[OK] Deleted existing release {tag}")
    except RuntimeError as e:
        if "(404)" not in str(e):
            raise

    created = api_json(
        rel_api,
        token,
        method="POST",
        payload={
            "tag_name": tag,
            "name": f"MiaUI Extended Extreme {tag}",
            "body": rel_notes,
            "draft": False,
            "prerelease": False,
        },
    )
    print(f"[OK] Created release: {created['html_url']}")
    for asset in assets:
        upload_asset(created["upload_url"], asset, token)

    print(f"[DONE] Published {created['html_url']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
