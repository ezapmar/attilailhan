#!/usr/bin/env python3
"""Share images for the walking routes: the night map, lit only along the walk, numbered stops, rain,
then the walk's name, one verse and our link. Same look as dupont_gorsel.py in the kaptan repo.

Writes docs/gorsel/yuruyus-N-post.html (Instagram post, 1080x1350), yuruyus-N-story.html (Instagram
story, 1080x1920) and yuruyus-N-x.html (X post, 1600x900) for every walk in src/rota.js. The page places the stop names itself when it opens.
PNG: Chrome --headless --screenshot --window-size=W,H on the HTML file, or tools of your choice.
"""
import json
import random
import re
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK))
from tools import rota  # noqa: E402

G = json.loads((KOK / "src/geo.json").read_text())
# verse on the image: stop id, verse line; the words come from the site data
DIZE = [("magots", 0), ("julien", 0), ("cyrano", 0), ("lyon", 0)]
BICIM = {  # canvas, box the walk must fit in (left, top, right, bottom), text block, title size
    "post": (1080, 1350, (120, 120, 900, 770), "left:72px;right:72px;bottom:72px", 100),
    # story: the app covers about 250 px at the top and 340 px at the bottom
    "story": (1080, 1920, (120, 300, 900, 1030), "left:72px;right:72px;bottom:340px", 100),
    "x": (1600, 900, (880, 90, 1400, 810), "left:84px;bottom:76px;width:700px", 96),
}


def harita(st: str, bl: str, k: float) -> str:
    v = 'vector-effect="non-scaling-stroke"'
    return (f'<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{G["small"]}" stroke="{st}" stroke-width="{1.5 * k}" {v}/>'
            f'<path d="{G["big"]}" stroke="{bl}" stroke-width="{2.6 * k}" {v}/></g>')


# (walk, format): {stop name: label position}, where the automatic pick reads as a neighbour's name
ELLE = {(0, "x"): {"Boulevard Raspail": 3, "Café de l’Écluse": 7}}


def sayfa(k: int, r: dict, tur: str) -> str:
    W, H, (x0, y0, x1, y1), yazi, punto = BICIM[tur]
    yol = [tuple(map(float, a.split(","))) for a in r["yol"][1:].split("L")]
    xs, ys = [p[0] for p in yol], [p[1] for p in yol]
    z = min((x1 - x0) / (max(xs) - min(xs)), (y1 - y0) / (max(ys) - min(ys)), 9.5)
    tx = (x0 + x1) / 2 - (min(xs) + max(xs)) / 2 * z
    ty = (y0 + y1) / 2 - (min(ys) + max(ys)) / 2 * z
    tr = f"translate({tx:.1f},{ty:.1f}) scale({z:.3f})"
    cizgi = "M" + "L".join(f"{x * z + tx:.1f},{y * z + ty:.1f}" for x, y in yol)
    durak = []
    for n in r["d"]:
        lon, lat = n.get("p") or n["yer"]["p"]
        durak.append({"n": n["yer"]["n"], "x": (lon - 2.222) * rota.C * rota.K * z + tx, "y": (48.906 - lat) * rota.K * z + ty,
                      "s": "belirsiz" if n["yer"].get("ol") and n["yer"]["s"] != "yok" else n["yer"]["s"]})
    i, satir = DIZE[k]
    d = next(n["yer"] for n in r["d"] if n["i"] == i)
    siir = re.match("“[^”]+”", d.get("si") or "“Kaptan”")[0]
    random.seed(1949 + k)
    yagmur = "".join(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x - b * .135:.0f}" y2="{y + b:.0f}"/>' for x, y, b in
                     ((random.random() * W, random.random() * H, 16 + random.random() * 28) for _ in range(130)))
    if tur == "x":
        perde = f'<rect width="{W}" height="{H}" fill="url(#yan)"/>'
    else:
        ust = 740 if tur == "post" else 1030
        perde = f'<rect y="{ust}" width="{W}" height="{H - ust}" fill="url(#alt)"/>'
    return f'''<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8">
<title>{r["n"]}</title>
<link href="https://fonts.googleapis.com/css2?family=Alegreya+Sans:wght@500;700&family=Alegreya:ital@1&family=Yeseva+One&display=swap" rel="stylesheet">
<style>
:root{{--bg:#19131b;--city:#231b26;--st:#3a2f3e;--bl:#5d4c62;--su:#0c0f0e;--suk:#57504f;--ink:#f1e9ef;--dim:#b9a9b8;--lila:#cfa9ee;--bakir:#d58a5c}}
html,body{{margin:0;background:var(--bg)}}
#g{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:var(--bg);color:var(--ink)}}
#g>svg{{position:absolute;left:0;top:0}}
.yazi{{position:absolute;{yazi}}}.yazi p,.yazi h1{{margin:0}}
.ust{{font:700 28px/1 "Alegreya Sans",sans-serif;color:var(--bakir)}}
h1{{font:400 {punto}px/1.02 "Yeseva One",serif;margin:16px 0 20px -4px!important;text-wrap:balance}}
.dize{{font:italic 42px/1.25 Alegreya,serif;color:var(--lila);text-wrap:balance}}
.siir{{font:500 26px/1.3 "Alegreya Sans",sans-serif;color:var(--dim);margin-top:8px!important}}
.son{{display:flex;align-items:center;justify-content:space-between;gap:24px;margin-top:34px}}
.olcu{{font:500 30px/1 "Alegreya Sans",sans-serif}}
.link{{font:700 34px/1 "Alegreya Sans",sans-serif;color:var(--bg);background:var(--bakir);padding:17px 28px 19px;border-radius:999px}}
#ad text{{font:700 25px "Alegreya Sans",sans-serif;fill:var(--ink);paint-order:stroke;stroke:#19131b;stroke-width:7px;stroke-linejoin:round}}
#no text{{font:700 21px "Alegreya Sans",sans-serif;text-anchor:middle;font-variant-numeric:lining-nums}}
</style></head><body><div id="g">
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true"><defs>
<linearGradient id="alt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#19131b" stop-opacity="0"/><stop offset=".22" stop-color="#19131b" stop-opacity=".93"/><stop offset=".34" stop-color="#19131b"/></linearGradient>
<linearGradient id="yan"><stop offset=".3" stop-color="#19131b" stop-opacity=".96"/><stop offset=".56" stop-color="#19131b" stop-opacity="0"/></linearGradient>
<filter id="b1" filterUnits="userSpaceOnUse" x="-300" y="-300" width="{W + 600}" height="{H + 600}"><feGaussianBlur stdDeviation="46"/></filter>
<filter id="b2" filterUnits="userSpaceOnUse" x="-300" y="-300" width="{W + 600}" height="{H + 600}"><feGaussianBlur stdDeviation="9"/></filter>
<mask id="isik" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><path d="{cizgi}" fill="none" stroke="#fff" stroke-width="130" stroke-linecap="round" stroke-linejoin="round" filter="url(#b1)"/></mask></defs>
<g transform="{tr}"><path d="{G["arr"]}" fill="var(--city)"/>{harita("var(--st)", "var(--bl)", 1)}
<path d="{G["eau"]}" fill="var(--su)" stroke="var(--suk)" stroke-width="1.4" vector-effect="non-scaling-stroke"/></g>
<path d="{cizgi}" fill="none" stroke="#d58a5c" stroke-opacity=".3" stroke-width="110" stroke-linecap="round" stroke-linejoin="round" filter="url(#b1)"/>
<g mask="url(#isik)"><g transform="{tr}">{harita("#8a6f86", "#e9b48f", 1.15)}</g></g>
<g stroke="rgba(225,208,228,.28)" stroke-width="1.5">{yagmur}</g>
{perde}
<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{cizgi}" stroke="#d58a5c" stroke-width="16" stroke-opacity=".7" filter="url(#b2)"/><path id="yol" d="{cizgi}" stroke="#f3b587" stroke-width="6"/></g>
<g id="no"></g><g id="ad"></g></svg>
<div class="yazi"><p class="ust">Attilâ İlhan’ın Paris’inde {k + 1}. yürüyüş</p><h1>{r["n"]}</h1><p class="dize">{d["v"][satir]}</p><p class="siir">{siir}</p>
<div class="son"><p class="olcu">{len(r["d"])} durak, yaklaşık {rota.km(r["m"])}</p><p class="link">attilailhan.ucer.us</p></div></div>
</div><script>
const D={json.dumps(durak, ensure_ascii=False)},E={json.dumps(ELLE.get((k, tur), {}), ensure_ascii=False)},W={W},H={H},R=19,NS='http://www.w3.org/2000/svg';
document.fonts.ready.then(()=>{{
 for(let k=0;k<60;k++)for(const a of D)for(const b of D){{if(a===b)continue;const x=b.x-a.x||1,y=b.y-a.y,u=Math.hypot(x,y),q=(2*R+5-u)/2;if(q>0){{a.x-=x/u*q;a.y-=y/u*q;b.x+=x/u*q;b.y+=y/u*q}}}}
 const no=document.querySelector('#no'),ad=document.querySelector('#ad'),yol=document.querySelector('#yol'),L=yol.getTotalLength(),iz=[];for(let i=0;i<L;i+=6){{const p=yol.getPointAtLength(i);iz.push([p.x,p.y])}}
 D.forEach((d,i)=>{{const dolu=d.s=='acik',c=d.s=='yok'?'#d58a5c':'#cfa9ee';no.insertAdjacentHTML('beforeend',`<circle cx="${{d.x}}" cy="${{d.y}}" r="${{R}}" fill="${{dolu?c:'#19131b'}}" stroke="${{c}}" stroke-width="3.5" ${{d.s=='belirsiz'?'stroke-dasharray="7 5"':''}}/><text x="${{d.x}}" y="${{d.y+7}}" fill="${{dolu?'#19131b':'#f1e9ef'}}">${{i+1}}</text>`)}});
 const t0=document.querySelector('.yazi').getBoundingClientRect(),kutu=[[t0.left-10,t0.top-16,t0.right,t0.bottom],...D.map(d=>[d.x-R,d.y-R,d.x+R,d.y+R])];window.eksik=[];
 for(const d of D){{const t=document.createElementNS(NS,'text');t.textContent=d.n;ad.append(t);const w=t.getComputedTextLength();let en=null;
  for(const [j,[x,y]] of [[R+9,8],[-R-9-w,8],[-w/2,-R-12],[-w/2,R+27],[R+3,-R-1],[R+3,R+17],[-R-3-w,-R-1],[-R-3-w,R+17],[-w*.78,-R-12],[-w*.78,R+27],[-w*.22,-R-12],[-w*.22,R+27]].entries()){{if(d.n in E&&E[d.n]!=j)continue;const r=[d.x+x-3,d.y+y-20,d.x+x+w+3,d.y+y+7];
   if(r[0]<28||r[2]>W-28||r[1]<28||r[3]>H-28||kutu.some(q=>r[0]<q[2]&&r[2]>q[0]&&r[1]<q[3]&&r[3]>q[1]))continue;
   const c=iz.filter(p=>p[0]>r[0]&&p[0]<r[2]&&p[1]>r[1]&&p[1]<r[3]).length+(Math.abs(x)==R+3||x==-R-3-w?15:0)+(x==-w*.78||x==-w*.22?4:0)+D.filter(o=>o!==d&&Math.hypot(Math.max(r[0]-o.x,0,o.x-r[2]),Math.max(r[1]-o.y,0,o.y-r[3]))<R+22).length*12;if(!en||c<en.c)en={{c,r,x:d.x+x,y:d.y+y}}}}
  if(en){{t.setAttribute('x',en.x);t.setAttribute('y',en.y);kutu.push(en.r)}}else{{t.remove();eksik.push(d.n)}}}}
 document.body.dataset.hazir=1}})
</script></body></html>'''


if __name__ == "__main__":
    out = KOK / "docs/gorsel"
    out.mkdir(parents=True, exist_ok=True)
    for k, r in enumerate(rota.walks()[0]):
        for tur in BICIM:
            (out / f"yuruyus-{k + 1}-{tur}.html").write_text(sayfa(k, r, tur))
            print(f"yuruyus-{k + 1}-{tur}.html", BICIM[tur][:2])
