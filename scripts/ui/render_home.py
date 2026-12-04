"""Static presentation, independent of manifest data and API endpoints."""
def render_home(sha, stamp, artifacts, sources, esc, base):
    def link(path, label, cls=""):
        return '<a class="'+cls+'" href="'+esc(path)+'">'+esc(label)+'</a>'
    def section(n, title, subtitle, body, id):
        return '<details id="'+id+'"><summary><span class="number">'+n+'</span><span class="title">'+title+'<small>'+subtitle+'</small></span></summary><div class="inside">'+body+'</div></details>'
    cards = [
        ("START HERE", "Kuiper modular agent start", "Canonical source keys and selective lookup for all agents.", "https://ventusltd.github.io/kuiper-belt/agents/"),
        ("MACHINE READABLE", "Manifest", "Artifact catalogue, source revision and SHA-256 checksums.", "MANIFEST.json"),
        ("ASSIGNMENT 003", "Active tasks", "Current scope, evidence and next engineering contribution.", "ACTIVE_TASKS.md"),
        ("HANDOVER", "Gemini notes", "Review inbox; patches require authorised integration.", "files/handoff/GEMINI_NOTES.md"),
    ]
    stories = "".join('<a class="story" href="'+esc(path)+'"><span class="kicker">'+esc(tag)+'</span><h3>'+esc(title)+'</h3><p>'+esc(desc)+'</p><span class="source">OPEN RESOURCE</span></a>' for tag,title,desc,path in cards)
    names = {"spiders":"Spider and Genome Spider","kuiper-belt":"Kuiper","vedic-":"Vedic","gridatlas":"GridAtlas","satnav":"SatNav","globalgrid2050":"GlobalGrid2050","neural-link-between-agents":"Neural Link"}
    source_rows = []
    for s in sources:
        name = s["repository"].split("/")[-1]
        source_rows.append('<li><strong>'+esc(names.get(name,name))+'</strong><small class="source-key">'+esc(s["commit"])+'</small>'+link(s["tree_url"],"Pinned source")+'</li>')
    source_body = '<p>Historical Increment 001–002 source pins. For current default-branch keys use Kuiper modular agent start. The snapshots below are not live acceptance.</p>'+link("files/context/SOURCES.json","Source index (JSON)","launch")+'<ul class="manifest-list">'+''.join(source_rows)+'</ul>'
    rows = ''.join('<li>'+link(a["pages_url"].removeprefix(base),a["title"])+link(a["raw_url"],"Raw GitHub")+'<small>'+esc(a["summary"])+'</small></li>' for a in artifacts)
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Public Gemini engineering context, source manifests and agent handovers for Ventus GlobalGrid2050."><title>GlobalGrid2050 | Gemini</title><link rel="stylesheet" href="assets/globalgrid2050.css"><link rel="stylesheet" href="assets/gemini.css"></head><body>'
        '<header><h1 class="brand">GLOBALGRID2050 / GEMINI</h1><p class="mission">Gemini Engineering Bridge</p><p class="bridge-intro">Gemini is an adapter into Kuiper: one shared engineering address space, not a separate estate database.</p></header>'
        '<main><nav class="bridge-nav" aria-label="Primary resources">'+link("https://globalgrid2050.com/","GlobalGrid2050")+link("https://ventusltd.github.io/kuiper-belt/agents/","Kuiper start")+link("MANIFEST.json","Manifest")+link("CONTEXT_BUNDLE.md","Context bundle")+link("ACTIVE_TASKS.md","Active tasks")+'</nav>'
        '<div class="meta"><strong>PUBLIC READ-ONLY · INCREMENT 003</strong>Source timestamp UTC: '+esc(stamp)+'<br>Source revision: <code>'+esc(sha)+'</code><br>'+str(len(artifacts))+' published artifacts · '+str(len(sources))+' source repositories</div>'
        '<section class="newspaper" aria-label="Engineering resources"><div class="masthead"><h2>GEMINI <span>INTELLIGENCE</span></h2><div class="strap"><span>Shared engineering context</span><span>Evidence before claims</span></div></div><div class="stories">'+stories+'</div></section>'
        '<h2 class="sections-heading">Browse sections</h2><section aria-label="Engineering directory">'
        +section("01","Engineering instruments","Spider · Genome Spider · Kuiper · Vedic",source_body,"instruments")
        +section("02","SatNav and GridAtlas","Architecture · schemas · routing profiles",'<p>Review verified sources before proposing new designs.</p>'+link("files/context/SATNAV_ARCHITECTURE.md","SatNav architecture","launch")+link("files/context/SCHEMAS_AND_PROFILES.md","Schemas and profiles","launch"),"satnav")
        +section("03","Agent coordination","Protocol · tasks · handovers",link("files/context/AGENT_PROTOCOL.md","Agent protocol","launch")+link("ACTIVE_TASKS.md","Active tasks","launch")+link("files/handoff/GEMINI_NOTES.md","Handoff inbox","launch"),"coordination")
        +'<section aria-label="Intelligence packets"><h2 class="sections-heading">Engineering intelligence packets</h2><ul class="manifest-list">'+''.join('<li>'+link(a["pages_url"].removeprefix(base),a["summary"])+'</li>' for a in artifacts if a["id"].startswith("packets/") and a["id"].endswith(".html"))+'</ul></section>'
        +section("04","Published catalogue","All artifacts · source and raw links",'<ul class="manifest-list">'+rows+'</ul>',"catalogue")
        +'</section></main><footer><p>Ventus Ltd · GlobalGrid2050 · Read-only AI interoperability.</p><p>Source timestamps are not live acceptance. No automatic engineering patch execution.</p><p>'+link("UI-SOURCES.md","UI provenance and licence")+'</p></footer></body></html>\n')
