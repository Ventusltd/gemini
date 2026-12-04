"""Bounded static packets from curated immutable source evidence."""
from xml.etree.ElementTree import Element, SubElement, tostring

def packet_documents(packets, esc, base):
    for p in packets:
        title=p["title"]
        lines=["# "+title,*p["sections"]]
        body="".join("<p>"+esc(x)+"</p>" for x in p["sections"])
        for s in p["sources"]:
            url="https://github.com/"+s["repository"]+"/tree/"+s["commit"]
            lines.append("## "+s["repository"]+" | "+s["branch"]+" | "+s["commit"]+"\n"+url)
            body+='<h2>'+esc(s["repository"])+'</h2><p>Branch: '+esc(s["branch"])+' · <a href="'+esc(url)+'">Commit '+esc(s["commit"])+'</a></p>'
            if s.get("public_url"):
                lines.append("Discovery target: "+s["public_url"])
                body+='<p><a href="'+esc(s["public_url"])+'">Public discovery target</a></p>'
            body+="<ul>"
            for f in s["files"]:
                url="https://github.com/"+s["repository"]+"/blob/"+s["commit"]+"/"+f
                lines.append("- "+f+" | "+url)
                body+='<li><a href="'+esc(url)+'">'+esc(f)+'</a></li>'
            body+="</ul>"
        for c in p.get("commands",[]):
            entry=[c["word"],c["signature"] or c["symbol"],"Inputs: "+"; ".join(c["inputs"]),"Output: "+c["output"],"Limits: "+c["limits"],"Evidence: "+c["receipt"],"Source SHA-256: "+c["source_sha256"]]
            lines.extend(entry)
            body+="<h2>"+esc(entry[0])+"</h2><p><code>"+esc(entry[1])+"</code></p>"+"".join("<p>"+esc(x)+"</p>" for x in entry[2:5])+'<p><a href="'+esc(c["receipt"])+'">Pinned source span</a> · SHA-256 '+esc(c["source_sha256"])+'</p>'
        slug=p["id"]
        md=("\n\n".join(lines)+"\n").encode()
        html=('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="'+esc(title)+'"><link rel="canonical" href="'+base+'packets/'+slug+'.html"><link rel="stylesheet" href="../assets/globalgrid2050.css"><title>'+esc(title)+' | GlobalGrid2050 Gemini</title></head><body><header><p class="brand">GLOBALGRID2050 / GEMINI</p><h1>'+esc(title)+'</h1><p><a href="../index.html">Bridge home</a> · <a href="'+slug+'.md">Markdown packet</a> · <a href="../MANIFEST.json">Manifest</a></p></header><main>'+body+'</main><footer>Curated evidence snapshot. No live acceptance implied.</footer></body></html>\n').encode()
        for ext,data in (("md",md),("html",html)):
            if len(data)>15000:
                raise ValueError("packet exceeds 15 KB: "+slug+"."+ext)
            yield "packets/"+slug+"."+ext,data,title

def sitemap(base, stamp, paths):
    root=Element("urlset",xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for path in sorted(set(paths)):
        entry=SubElement(root,"url")
        SubElement(entry,"loc").text=base+path
        SubElement(entry,"lastmod").text=stamp
    return tostring(root,encoding="utf-8",xml_declaration=True)+b"\n"
