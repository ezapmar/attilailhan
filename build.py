"""Build site/index.html from src/ (template, venue data, map geometry)."""
from pathlib import Path

from tools import hakkinda, rota, seo

CFG = {
    "url": "https://attilailhan.ucer.us/",
    "name": "Attilâ İlhan’ın Paris’i",
    "title": "Attilâ İlhan’ın Paris’i",
    "description": "Attilâ İlhan’ın şiirlerindeki Paris ve Fransa. Adı geçen yerlerin dizeleri, adresleri, bugünkü durumları ve dönem fotoğrafları.",
    "about": {"@type": "Person", "name": "Attilâ İlhan", "sameAs": "https://tr.wikipedia.org/wiki/Attil%C3%A2_%C4%B0lhan"},
    "related": [("Hakkında: bu haritayı nasıl yaptım, sürümler", "https://attilailhan.ucer.us/hakkinda/"), ("Kaptan haritası: yalnız “Kaptan” şiiri", "https://kaptan.ucer.us/")],
}

src = Path(__file__).parent / "src"
html = (src / "tpl.html").read_text()
html = html.replace("/*DATA*/", (src / "data.js").read_text())
html = html.replace("/*YENI*/", (src / "yeni.js").read_text())
html = html.replace("/*SOKAK*/", (src / "sokak.js").read_text())
yuruyus = rota.walks()
html = html.replace("/*ROTA*/", rota.script(yuruyus)).replace("<!--ROTA-MENU-->", rota.menu(yuruyus)).replace("<!--ROTA-->", rota.html(yuruyus))
html = html.replace("<!--SURUM-->", hakkinda.line(src))
html = html.replace("/*GEO*/", (src / "geo.json").read_text())
out = Path(__file__).parent / "site" / "index.html"
html = seo.apply(html, src, out.parent, CFG)
out.write_text(html)
llms = out.parent / "llms.txt"
llms.write_text(llms.read_text().replace("## Kaptan’ın masası", rota.llms(yuruyus) + "## Kaptan’ın masası", 1))
hakkinda.write(src, out.parent, len(yuruyus[0]))
print(out, len(html))
