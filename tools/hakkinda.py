"""About page and version line. Called by build.py.

src/surum.json holds the versions, newest first: s number, t publish date, b title, m what changed.
The about page takes its colours, theme script, fonts and visit counter from src/tpl.html, and its
place counts from the venue data, so neither is written twice.
"""
import datetime
import json
import re
from pathlib import Path

from tools import seo

AY = "Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık".split()
SAYI = "sıfır bir iki üç dört beş altı yedi sekiz dokuz on".split()


def versions(src: Path) -> list:
    v = json.loads((src / "surum.json").read_text())
    key = [(x["t"], [int(n) for n in x["s"].split(".")]) for x in v]
    if key != sorted(key, reverse=True) or len({x["s"] for x in v}) != len(v):
        raise SystemExit("surum.json: versions must be unique and newest first")
    return v


def tarih(iso: str) -> str:
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {AY[d.month - 1]} {d.year}"


def line(src: Path) -> str:
    """Version line at the foot of the map page."""
    v = versions(src)[0]
    return (f'<footer class="band surum"><p><a href="/hakkinda/">Bu haritayı nasıl yaptım?</a></p>'
            f'<p class="kun"><a href="/hakkinda/#surumler">Sürüm {v["s"]}</a>, {tarih(v["t"])}</p></footer>')


def take(tpl: str, pattern: str) -> str:
    m = re.findall(pattern, tpl, re.M | re.S)
    if not m:
        raise SystemExit(f"hakkinda: {pattern!r} not found in tpl.html")
    return "\n".join(m)


def write(src: Path, site: Path, walks: int) -> None:
    tpl, data, v = (src / "tpl.html").read_text(), seo.load(src), versions(src)
    say = lambda s: str(sum(d.get("s") == s for d in data["D"]))
    fields = {
        "/*RENK*/": take(tpl, r"^:root[^\n]*$"),
        "<!--TEMA-->": take(tpl, r"^<script>\{let t=null[^\n]*</script>$"),
        "<!--FONT-->": take(tpl, r'^<link (?:rel="preconnect"|href="https://fonts)[^\n]*$'),
        "<!--SAYAC-->": take(tpl, r"<!-- Cloudflare Web Analytics -->.*?<!-- End Cloudflare Web Analytics -->"),
        "{{HEPSI}}": str(len(data["D"]) + len(data["U"])), "{{PARIS}}": str(len(data["D"])), "{{UZAK}}": str(len(data["U"])),
        "{{ACIK}}": say("acik"), "{{YOK}}": say("yok"), "{{BELIRSIZ}}": say("belirsiz"), "{{YURUYUS}}": SAYI[walks],
        "{{SURUM}}": v[0]["s"], "{{TARIH}}": tarih(v[0]["t"]),
        "<!--SURUMLER-->": "".join(
            f'<li><div><b>{x["s"]}</b><time datetime="{x["t"]}">{tarih(x["t"])}</time></div>'
            f'<div><h3>{x["b"]}</h3><p>{x["m"]}</p></div></li>' for x in v),
    }
    page = (src / "hakkinda.html").read_text()
    for old, new in fields.items():
        page = seo.fill(page, old, new)
    (site / "hakkinda").mkdir(exist_ok=True)
    (site / "hakkinda" / "index.html").write_text(page)
    # seo.py is shared with the kaptan repo and knows one page, so the second address is added here.
    sm = site / "sitemap.xml"
    sm.write_text(seo.fill(sm.read_text(), "</urlset>", f'<url><loc>https://attilailhan.ucer.us/hakkinda/</loc><lastmod>{v[0]["t"]}</lastmod></url>\n</urlset>'))
