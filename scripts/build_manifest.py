"""Deterministic static publication; Python 3.11+, standard library."""
import os
import json
import hashlib
import datetime
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
BASE = "https://ventusltd.github.io/gemini/"
RAW = "https://raw.githubusercontent.com/Ventusltd/gemini/main/"
ALLOWED = {".md", ".json", ".py", ".sql"}
LIMIT = 512 * 1024

def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def write(path, data):
    p = DOCS / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))

def build():
    sha = os.environ["BRIDGE_SOURCE_SHA"]
    stamp = datetime.datetime.fromisoformat(os.environ["BRIDGE_SOURCE_DATE"].replace("Z", "+00:00")).astimezone(datetime.timezone.utc).isoformat()
    if len(sha) != 40 or any(c not in "0123456789abcdef" for c in sha):
        raise ValueError("invalid source SHA")
    artifacts = []
    expected = set()
    def publish(repo_path, dest, data, category, summary):
        write(dest, data)
        expected.add(dest)
        artifacts.append(dict(id=dest, title=pathlib.Path(repo_path).stem.replace("_", " "), category=category, repo_path=repo_path, pages_url=BASE+dest, raw_url=RAW+repo_path, sha256=hashlib.sha256(data).hexdigest(), summary=summary))
    for folder in ("context", "handoff"):
        for p in sorted((ROOT / folder).rglob("*")):
            if p.is_symlink():
                raise ValueError("symlinks not permitted")
            if not p.is_file() or p.suffix.lower() not in ALLOWED:
                continue
            rel = p.relative_to(ROOT).as_posix()
            if any(not (c.isascii() and (c.isalnum() or c in "/._-")) for c in rel):
                raise ValueError("unsafe path: "+rel)
            data = p.read_bytes()
            if len(data) > LIMIT:
                raise ValueError("artifact exceeds limit: "+rel)
            content = data.decode("utf-8")
            category = "handoff" if folder == "handoff" else "satnav" if "SATNAV" in rel else "grid_data" if "SCHEMAS" in rel else "architecture"
            summary = next((line.strip("# ").strip() for line in content.splitlines() if line.strip()), rel)[:180]
            publish(rel, "files/"+rel, data, category, summary)
    bundle = []
    for name in ("ACTIVE_TASKS.md", "SATNAV_ARCHITECTURE.md", "SCHEMAS_AND_PROFILES.md", "AGENT_PROTOCOL.md", "SOURCES.json"):
        rel = "context/"+name
        bundle.append("=== FILE: "+rel+" ===\n"+(ROOT / rel).read_text(encoding="utf-8"))
    publish("docs/CONTEXT_BUNDLE.md", "CONTEXT_BUNDLE.md", "\n\n".join(bundle).encode("utf-8"), "architecture", "Compact entry point for independent AI review")
    publish("context/ACTIVE_TASKS.md", "ACTIVE_TASKS.md", (ROOT/"context/ACTIVE_TASKS.md").read_bytes(), "architecture", "Current review assignment")
    for p in sorted((DOCS/"files").rglob("*")):
        if p.is_file() and p.relative_to(DOCS).as_posix() not in expected:
            p.unlink()
    manifest = dict(schema="ventus.gemini.bridge.v1", generated_at_utc=stamp, source_commit=sha, repo="Ventusltd/gemini", pages_base_url=BASE, raw_base_url=RAW, artifacts=artifacts)
    write("MANIFEST.json", json.dumps(manifest, indent=2, sort_keys=True)+"\n")
    rows = "".join('<li><a href="'+esc(a["pages_url"].removeprefix(BASE))+'">'+esc(a["title"])+'</a> | <a href="'+esc(a["raw_url"])+'">raw</a> - '+esc(a["summary"])+'</li>' for a in artifacts)
    write("index.html", '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Gemini | Ventus</title><style>body{font:17px/1.6 system-ui;max-width:820px;margin:4rem auto;padding:0 1rem}a{color:#1556ad}code{overflow-wrap:anywhere}li{margin:.5rem 0}</style><main><h1>Gemini Engineering Bridge</h1><p>Ventus / GlobalGrid2050 | public read-only context</p><p>Source revision: <code>'+esc(sha)+'</code><br>Source timestamp UTC: '+esc(stamp)+'</p><p><a href="MANIFEST.json">Manifest</a> | <a href="CONTEXT_BUNDLE.md">Context bundle</a> | <a href="ACTIVE_TASKS.md">Active tasks</a></p><h2>Published files</h2><ul>'+rows+'</ul><p>Source timestamps are not live acceptance. Verify exact-head CI independently. No automatic deployment of engineering patches.</p></main></html>\n')
    write(".nojekyll", b"")
    print("Published", len(artifacts), "artifacts from", sha)

if __name__ == "__main__":
    build()
