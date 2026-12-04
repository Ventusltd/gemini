"""Deterministic static publication; Python 3.11+, standard library."""
import os
import json
import hashlib
import datetime
import pathlib
from ui.render_home import render_home
from ui.packets import packet_documents, sitemap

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
    packet_index = json.loads((ROOT/"context/PACKETS.json").read_text(encoding="utf-8"))
    for dest, data, summary in packet_documents(packet_index["packets"], esc, BASE):
        publish("docs/"+dest, dest, data, "packet", summary)
    receipt = (ROOT/"handoff/GEMINI_INC_001.md").read_bytes()
    publish("handoff/GEMINI_INC_001.md", "handoff/GEMINI_INC_001.md", receipt, "handoff", "Gemini report digest")
    for p in (DOCS/"packets").glob("*"):
        if p.is_file() and p.relative_to(DOCS).as_posix() not in expected:
            p.unlink()
    write("sitemap.xml", sitemap(BASE, stamp, ["", "index.html", "MANIFEST.json"]+list(expected)))
    write("robots.txt", "User-agent: *\nAllow: /\nSitemap: "+BASE+"sitemap.xml\n")
    manifest = dict(schema="ventus.gemini.bridge.v1", generated_at_utc=stamp, source_commit=sha, repo="Ventusltd/gemini", pages_base_url=BASE, raw_base_url=RAW, artifacts=artifacts)
    write("MANIFEST.json", json.dumps(manifest, indent=2, sort_keys=True)+"\n")
    # Keep machine-readable artifacts identical; render the directory from the same manifest.
    source_index = json.loads((ROOT / "context/SOURCES.json").read_text(encoding="utf-8"))
    source_rows = []
    for source in source_index["sources"]:
        name = source["repository"].split("/")[-1]
        public_url = "https://ventusltd.github.io/" + name + "/"
        if name == "globalgrid2050":
            public_url = "https://www.globalgrid2050.com/"
        links = '<a href="' + esc(source["tree_url"]) + '">Pinned source</a>'
        if name in ("spiders", "kuiper-belt", "vedic-", "gridatlas", "satnav", "globalgrid2050"):
            links += '<a href="' + esc(public_url) + '">Public website</a>'
        if name == "spiders":
            links += '<a href="' + esc(source["tree_url"] + "/species/genome-spider") + '">Genome Spider</a>'
        source_rows.append('<li><strong>' + esc(name) + '</strong><small>' + esc(source["commit"]) + '</small>' + links + '</li>')
    cards = []
    for label, title, desc, href in (
        ("Assignment", "Active tasks", "Read the current independent engineering review.", "ACTIVE_TASKS.md"),
        ("Context", "Context bundle", "One compact document for AI retrieval.", "CONTEXT_BUNDLE.md"),
        ("Evidence", "Source index", "Immutable repository revisions and source links.", "files/context/SOURCES.json"),
        ("Protocol", "Agent coordination", "Reuse existing work; return evidence and bounded patches.", "files/context/AGENT_PROTOCOL.md"),
    ):
        cards.append('<a class="story" href="' + esc(href) + '"><span class="kicker">' + esc(label) + '</span><h3>' + esc(title) + '</h3><p>' + esc(desc) + '</p><span class="source">Open document</span></a>')
    sources = json.loads((ROOT/"context/SOURCES.json").read_text(encoding="utf-8"))["sources"]
    write("index.html", render_home(sha, stamp, artifacts, sources, esc, BASE))
    for name in ("globalgrid2050.css", "gemini.css"):
        write("assets/"+name, (ROOT/"scripts/ui"/name).read_bytes())
    for name in ("UI-SOURCES.md", "PIPELINE-LICENSE.txt", "PIPELINE-NOTICE.txt"):
        write(name, (ROOT/"scripts/ui"/name).read_bytes())
    write(".nojekyll", b"")
    print("Published", len(artifacts), "artifacts from", sha)

if __name__ == "__main__":
    build()
