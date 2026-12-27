"""Walking routes for attilailhan.ucer.us, from src/rota.js.

`python3 tools/rota.py` writes src/rota-yol.json (walking lines and distances). Run it after changing
stops, then run build.py, which imports html(), script() and llms() from here.

Lines are shortest paths over the page's own street network (Ville de Paris, ODbL), so no routing
service is needed. The network has no pavements, stairs or garden paths; lengths are approximate.
"""
import heapq
import json
import math
import re
import subprocess
from pathlib import Path

SRC = Path(__file__).parent.parent / "src"
K, C = 7650, math.cos(math.radians(48.86))
METRE = 111200 / K  # one map unit in metres
PACE = 4200 / 60  # metres a minute, an unhurried walk


def load() -> dict:
    js = "\n".join((SRC / n).read_text() for n in ("data.js", "yeni.js", "sokak.js", "rota.js"))
    dump = "const fs=require('fs');process.stdout.write(JSON.stringify(new Function(fs.readFileSync(0,'utf8')+'\\nreturn {D,ROTA,SOKAK}')()))"
    return json.loads(subprocess.run(["node", "-e", dump], input=js, capture_output=True, text=True, check=True).stdout)


def walks() -> tuple:
    """Routes with their line and distances; stops carry the place (`yer`) and the metres from the last stop."""
    data, yol = load(), json.loads((SRC / "rota-yol.json").read_text())
    yer = {d["id"]: d for d in data["D"]}
    for r, y in zip(data["ROTA"], yol, strict=True):
        if [n["i"] for n in r["d"]] != y["i"]:
            raise SystemExit(f"rota: stops of {r['n']} changed, run python3 tools/rota.py first")
        r.update(yol=y["yol"], m=sum(y["m"]), foto=data["SOKAK"][r["f"][0]][r["f"][1]])
        for n, m in zip(r["d"], [0] + y["m"]):
            n.update(yer=yer[n["i"]], m=m, yan=[yer[k] for k in n.get("y", [])])
    disarida = [d for d in data["D"] if not any(d["id"] in (n["i"], *n.get("y", [])) for r in data["ROTA"] for n in r["d"])]
    return data["ROTA"], disarida


def sure(m: int) -> str:
    dk = round(m / PACE / 5) * 5
    return (f"{dk // 60} saat " if dk >= 60 else "") + (f"{dk % 60} dakika" if dk % 60 else "")


def km(m: int) -> str:
    return f"{m / 1000:.1f}".replace(".", ",") + " km"


def dize(n: dict) -> tuple:
    d = n["yer"]
    if n.get("e"):
        return d["e"][0][1][0], d["e"][0][2]
    return d["v"][n.get("v", 0)], d.get("si") or "“Kaptan”, Sisler Bulvarı"


def gmaps(r: dict) -> str:
    p = [f"{n['yer']['p'][1]}%2C{n['yer']['p'][0]}" for n in r["d"] if n.get("g") != 0]
    if len(p) > 11:
        raise SystemExit(f"rota: {r['n']} has {len(p) - 2} waypoints, Google Maps takes 9; set g:0 on some")
    return ("https://www.google.com/maps/dir/?api=1&amp;travelmode=walking"
            f"&amp;origin={p[0]}&amp;destination={p[-1]}&amp;waypoints={'%7C'.join(p[1:-1])}")


def html(data: tuple) -> str:
    rota, disarida = data
    out = ""
    for k, r in enumerate(rota):
        ad, kunye, kaynak_ad, url = r["foto"]
        out += (f'<details class="yur" data-r="{k}"{" open" if not k else ""}><summary><h3>{r["n"]}</h3>'
                f'<span>{r["z"]}. {len(r["d"])} durak, yaklaşık {km(r["m"])}, durmadan {sure(r["m"]).strip()}</span></summary>'
                f'<div class="yurbas"><figure><img loading="lazy" src="foto/sokak-{ad}.jpg" alt="{re.sub("<[^>]+>", "", kunye)}">'
                f'<figcaption class="kun">{kunye} {kaynak_ad} <a href="{url}" target="_blank" rel="noopener">Kaynak</a></figcaption></figure>'
                f'<div><p>{r["a"]}</p><button class="ana" data-yuru="{k}">Haritada göster</button>'
                f'<a class="gmap" href="{gmaps(r)}" target="_blank" rel="noopener">Google Haritalar’da yürü</a></div></div><ol>')
        for n in r["d"]:
            v, si = dize(n)
            uzak = f" <span class=\"mt\">Yaklaşık {max(50, round(n['m'] / 50) * 50)}&nbsp;m.</span>" if n["m"] else ""
            yan = "".join(f'<button data-git="{d["id"]}">{d["n"]}</button>' for d in n["yan"])
            out += (f'<li data-i="{n["i"]}"><h4><button data-git="{n["i"]}" aria-label="{n["yer"]["n"]}, haritada göster">{n["yer"]["n"]}</button></h4>'
                    f'<p class="dize">{v}</p><p class="kun">{si}</p>'
                    f'<dl><dt>Yol</dt><dd>{n["t"]}{uzak}</dd><dt>Bak</dt><dd class="bak">{n["b"]}</dd></dl>'
                    + (f'<p class="oteki">Yanı başında:{yan}</p>' if yan else "") + "</li>")
        out += "</ol></details>"
    return out + ('<p class="oteki dis">Yürüyüşlerin dışında kalanlar, metro ister:'
                  + "".join(f'<button data-git="{d["id"]}">{d["n"]}</button>' for d in disarida) + "</p>")


def script(data: tuple) -> str:
    """What the map needs: menu name, stop ids in order, neighbours, line."""
    return json.dumps([{"d": [n["i"] for n in r["d"]], "y": [d["id"] for n in r["d"] for d in n["yan"]], "yol": r["yol"]}
                       for r in data[0]], ensure_ascii=False, separators=(",", ":"))


def menu(data: tuple) -> str:
    return "".join(f'<option value="r{k}">{k + 1}. {r["k"]}</option>' for k, r in enumerate(data[0]))


def llms(data: tuple) -> str:
    """Route summary for llms.txt; no verse, like the rest of that file."""
    t = ["## Yürüyüş rotaları", "", "Sıra ve güzergâh sitenin önerisi, şair böyle bir rota bırakmadı. Mesafeler yaklaşık.", ""]
    t += [f"- **{r['n']}** ({km(r['m'])}): " + ", ".join(n["yer"]["n"] for n in r["d"]) for r in data[0]]
    return "\n".join(t) + "\n\n"


def lines() -> None:
    data = load()
    xy = lambda p: ((p[0] - 2.222) * C * K, (48.906 - p[1]) * K)
    yer = {d["id"]: xy(d["p"]) for d in data["D"]}
    geo = json.loads((SRC / "geo.json").read_text())

    lines = [[tuple(map(float, a.split(","))) for a in s.split("L")] for s in re.findall(r"M([^MZ]+)", geo["small"] + geo["big"])]
    segs = [(a, b) for l in lines for a, b in zip(l, l[1:]) if a != b]
    ends = {p for l in lines for p in (l[0], l[-1])}


    def foot(p, a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]
        t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
        return (a[0] + t * dx, a[1] + t * dy)


    graph = {}


    def link(a, b, extra=1.0):
        if a != b:
            w = math.dist(a, b) * extra
            for u, v in ((a, b), (b, a)):
                graph.setdefault(u, {})[v] = min(w, graph.get(u, {}).get(v, 1e9))


    # geo.py dropped streets shorter than 4 units and moved junctions a little, so a street end is joined
    # to every street within NEAR units (about 50 m); GAP makes that dearer than walking on a drawn street.
    NEAR, GAP = 3.5, 1.6
    cells = {}
    for p in ends:
        cells.setdefault((int(p[0] // 8), int(p[1] // 8)), []).append(p)
    extra = {}
    for i, (a, b) in enumerate(segs):
        on = [a, b]
        x0, x1, y0, y1 = (f(a[k], b[k]) + d for k in (0, 1) for f, d in ((min, -NEAR), (max, NEAR)))
        for cx in range(int(x0 // 8), int(x1 // 8) + 1):
            for cy in range(int(y0 // 8), int(y1 // 8) + 1):
                for p in cells.get((cx, cy), ()):
                    q = foot(p, a, b)
                    if math.dist(p, q) < NEAR:
                        link(p, q, GAP)
                        on.append(q)
        extra[i] = on
    stops = [n for r in data["ROTA"] for n in r["d"]]
    pts = {}
    for n in stops:
        p = xy(n["p"]) if n.get("p") else yer[n["i"]]
        i = min(range(len(segs)), key=lambda i: math.dist(p, foot(p, *segs[i])))
        q = foot(p, *segs[i])
        extra[i].append(q)
        link(p, q)
        pts[n["i"]] = p
    for i, (a, b) in enumerate(segs):
        on = sorted(set(extra[i]), key=lambda q: math.dist(a, q))
        for u, v in zip(on, on[1:]):
            link(u, v)


    def route(a, b):
        dist, prev, heap = {a: 0}, {}, [(0, a)]
        while heap:
            d, u = heapq.heappop(heap)
            if u == b:
                break
            if d > dist[u]:
                continue
            for v, w in graph[u].items():
                if d + w < dist.get(v, 1e9):
                    dist[v], prev[v] = d + w, u
                    heapq.heappush(heap, (d + w, v))
        if b not in dist:
            raise SystemExit(f"no way between {a} and {b}")
        way = [b]
        while way[-1] != a:
            way.append(prev[way[-1]])
        return way[::-1]


    out = []
    for r in data["ROTA"]:
        ids, way, m = [n["i"] for n in r["d"]], [], []
        for n, a, b in zip(r["d"][1:], ids, ids[1:]):
            # `u`: corner points that keep the walk on the street the text names.
            # `duz`: the last stretch crosses a garden or stairs the network lacks, drawn as a straight line.
            via = [pts[a]] + [min(graph, key=lambda g: math.dist(g, xy(c))) for c in n.get("u", [])]
            leg = [via[0]]
            for u, v in zip(via, via[1:]):
                leg += route(u, v)[1:]
            leg += [pts[b]] if n.get("duz") else route(via[-1], pts[b])[1:]
            m.append(round(sum(map(math.dist, leg, leg[1:])) * METRE))
            way += leg if not way else leg[1:]
        print(r["n"], sum(m), "m", list(zip(ids[1:], m)))
        out.append({"i": ids, "yol": "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in way), "m": m})
    (SRC / "rota-yol.json").write_text(json.dumps(out, separators=(",", ":")))


if __name__ == "__main__":
    lines()
