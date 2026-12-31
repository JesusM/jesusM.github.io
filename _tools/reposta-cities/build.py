#!/usr/bin/env python3
"""Builds a page per town with the day's fuel prices: reposta/gasolineras/<town>/.

    python3 _tools/reposta-cities/build.py preciosEESS_es.xls

The price file is the official public download of all stations, from
https://geoportalgasolineras.es (Descargar ficheros). A .csv with the same
columns also works. GitHub runs this every day: .github/workflows/fuel-prices.yml.

Towns are listed in cities.txt. The build stops without touching any page when
the file looks incomplete or old, so the pages keep their last good prices, and
the date they show stays true.
"""
import csv, datetime as dt, html, importlib.util, json, math, pathlib, re, sys, unicodedata

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
spec = importlib.util.spec_from_file_location("landing", HERE.parent / "reposta-page" / "build.py")
landing = importlib.util.module_from_spec(spec)
spec.loader.exec_module(landing)
SITE, PLAY, PLAY_SVG = landing.SITE, landing.PLAY, landing.PLAY_SVG

BASE = "/reposta/gasolineras/"
TOP = 10                # stations listed per fuel
TANK = 50               # litres in the savings example
MIN_STATIONS = 9000     # the whole of Spain has about 11,400
MAX_FILE_AGE = dt.timedelta(days=2)
MAX_PRICE_AGE = dt.timedelta(days=15)  # stations must report every week
MONTHS = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()

COLUMNS = {
    "province": "provincia", "town": "municipio", "address": "direccion",
    "lon": "longitud", "lat": "latitud", "taken": "toma de datos",
    "g95": "precio gasolina 95 e5", "g98": "precio gasolina 98 e5",
    "diesel": "precio gasoleo a", "dieselp": "precio gasoleo premium",
    "glp": "precio gases licuados del petroleo",
    "brand": "rotulo", "sale": "tipo venta", "hours": "horario",
}
FUELS = [("g95", "gasolina-95", "Gasolina 95", "la gasolina 95"), ("diesel", "diesel", "Diésel", "el diésel")]
EXTRA = [("g98", "Gasolina 98"), ("dieselp", "Diésel premium"), ("glp", "GLP (autogás)")]

TOWN_NAMES = {"Vitoria-Gasteiz": "Vitoria", "Donostia-San Sebastián": "San Sebastián"}
PROVINCE_NAMES = {
    "ARABA/ÁLAVA": "Álava", "BALEARS (ILLES)": "Baleares", "CASTELLÓN / CASTELLÓ": "Castellón",
    "CORUÑA (A)": "A Coruña", "PALMAS (LAS)": "Las Palmas", "RIOJA (LA)": "La Rioja",
    "SANTA CRUZ DE TENERIFE": "Santa Cruz de Tenerife", "VALENCIA / VALÈNCIA": "Valencia",
}
# Words that keep their own capitals: brands, and Roman numerals in street names.
BRANDS = {b.lower(): b for b in ("BP", "GLP", "GNC", "ON365", "DISA", "Q8", "E.Leclerc", "PCAN", "GM", "ASC", "BdMed", "IDS",
                                 "II", "III", "IV", "VI", "VII", "VIII", "IX", "XI", "XII", "XIII", "XXIII")}
BRANDS |= {"bonarea": "bonÀrea", "gmoil": "GM Oil"}
SMALL = {"de", "del", "la", "las", "los", "el", "y", "a", "en", "con", "i", "e", "d", "da", "do", "dos", "das"}

esc = landing.esc


def plain(s):
    s = unicodedata.normalize("NFD", str(s)).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", s).strip().lower()


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", plain(s)).strip("-")


def number(v):
    try:
        return float(str(v).replace(",", "."))
    except ValueError:
        return None


def moment(v):
    for fmt in ("%d/%m/%Y %H:%M:%S", "%d/%m/%Y %H:%M", "%d/%m/%Y"):
        try:
            return dt.datetime.strptime(str(v).strip(), fmt)
        except ValueError:
            pass
    return None


def town_name(raw):
    if raw in TOWN_NAMES:
        return TOWN_NAMES[raw]
    name = raw.split("/")[0]
    m = re.fullmatch(r"(.+) \((.+)\)", name)
    if not m:
        return name
    article = m[2][0].upper() + m[2][1:]
    return article + ("" if article.endswith("'") else " ") + m[1]


STREET = {"cl": "Calle", "c/": "Calle", "av": "Avenida", "avda": "Avenida", "avd": "Avenida", "cr": "Carretera",
          "ctra": "Carretera", "pg": "Polígono", "pol": "Polígono", "pz": "Plaza", "ps": "Paseo"}


def tidy(text):
    """The file is in capitals: CALLE DE LA LUZ, S/N -> Calle de la Luz, s/n. Road codes stay."""
    out = []
    for i, w in enumerate(re.sub(r"\s+", " ", text).strip(" ,").split(" ")):
        low = w.lower()
        if low.strip(".,") in BRANDS:
            w = low.replace(low.strip(".,"), BRANDS[low.strip(".,")])
        elif re.fullmatch(r"s[/,.]?n\.?,?", low):
            w = "s/n"
        elif not i and low.strip(".,") in STREET:
            w = STREET[low.strip(".,")]
        elif low.strip(".,") == "km":
            w = low
        elif any(c.isdigit() for c in w):
            pass
        elif i and low in SMALL:
            w = low
        else:
            w = re.sub(r"[^\W\d_]+", lambda m: m[0].capitalize(), low)
        out.append(w)
    # Some stations write the street type twice: Calle Avenida de la Paz.
    text = re.sub(r"^(\w+) \1 ", r"\1 ", " ".join(out), flags=re.I)
    return re.sub(r"^Calle (?=(Avenida|Carretera|Plaza|Paseo|Camino|Ronda) )", "", text)


def hours(text):
    text = re.sub(r"\s+", " ", text).strip()
    if text in ("L-D: 24H", "L-D: 00:00-23:59", "L-D: 00:00-00:00"):
        return "Abierta 24 horas"
    return re.sub(r"^L-D: ", "Todos los días, ", text).replace("24H", "24 h")


def eur(p):
    return f"{p:.3f}".replace(".", ",")


def money(v):
    return f"{v:.2f}".replace(".", ",")


def date_text(d):
    return f"{d.day} de {MONTHS[d.month - 1]} de {d.year}"


def rows(path):
    if path.suffix == ".csv":
        with path.open(encoding="utf-8", newline="") as f:
            return list(csv.reader(f))
    import xlrd
    sheet = xlrd.open_workbook(str(path)).sheet_by_index(0)
    return [sheet.row_values(r) for r in range(sheet.nrows)]


def load(path, now):
    table = rows(path)
    head = next((i for i, r in enumerate(table[:15]) if {"provincia", "rotulo"} <= {plain(c) for c in r}), None)
    if head is None:
        sys.exit(f"No header row found. First rows: {table[:5]}")
    names = [plain(c) for c in table[head]]
    missing = [c for c in COLUMNS.values() if c not in names]
    if missing:
        sys.exit(f"Columns missing: {missing}. The file has: {names}")
    col = {k: names.index(c) for k, c in COLUMNS.items()}
    stations, total = [], 0
    for r in table[head + 1:]:
        s = {k: str(r[i]).strip() for k, i in col.items()}
        if not s["province"]:
            continue
        total += 1
        s["taken"] = moment(s["taken"])
        if s["sale"].upper() != "P" or not s["taken"]:  # P = open to the public
            continue
        for k in ("lat", "lon"):
            s[k] = number(s[k])
        for k in ("g95", "g98", "diesel", "dieselp", "glp"):
            p = number(s[k])
            s[k] = p if p and 0.4 < p < 4 else None
        stations.append(s)
    if not stations:
        sys.exit("No public stations in the file")
    # A clock running ahead at one station must not date the whole page.
    updated = max((s["taken"] for s in stations if s["taken"] <= now), default=None)
    if not updated or now - updated > MAX_FILE_AGE:
        sys.exit(f"The newest price is from {updated}: too old, pages left as they were")
    fresh = [s for s in stations if updated - s["taken"] <= MAX_PRICE_AGE]
    print(f"{total} stations, {len(stations)} public, {len(fresh)} with a recent price, updated {updated}")
    return fresh, updated, total


def cities():
    out = []
    for line in (HERE / "cities.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        province, towns = line.split(":", 1)
        for t in (t.strip() for t in towns.split(";")):
            name = town_name(t)
            out.append({"key": (plain(province), plain(t)), "name": name, "slug": slugify(name),
                        "province": PROVINCE_NAMES.get(province, province.title())})
    slugs = [c["slug"] for c in out]
    assert len(set(slugs)) == len(slugs), "two towns share a slug"
    return out


def mean(values):
    return sum(values) / len(values)


def distance(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (*a, *b))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


def play_button(campaign):
    href = esc(f"{PLAY}&referrer=utm_source%3Dwebsite%26utm_medium%3Dcity%26utm_campaign%3D{campaign}")
    return (f'<a class="play-button" href="{href}" target="_blank" rel="noopener noreferrer">{PLAY_SVG}'
            f'<span><small>Disponible en</small><strong>Google Play</strong></span></a>')


def shell(title, description, path, ld, body):
    url = SITE + path
    body = re.sub(r"(\d) €", "\\1\u00a0€", body)  # keep the price and its unit on one line
    return f'''<!DOCTYPE html>
<!-- Generated by _tools/reposta-cities/build.py: don't edit by hand, it is rewritten every day. -->
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#ff8a3d">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Reposta">
<meta property="og:locale" content="es_ES">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:image" content="{SITE}/reposta/img/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="google-play-app" content="app-id=com.jesusm.fuelstations">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(",", ":"))}</script>
<link rel="icon" type="image/png" href="/reposta/img/icon.png">
<link rel="apple-touch-icon" href="/reposta/img/icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{BASE}style.css">
</head>
<body>
<header class="topbar"><div class="container">
<a class="brand" href="/reposta/"><span class="app-icon"><img src="/reposta/img/icon.png" alt="" width="40" height="40"></span>Reposta</a>
<nav><a href="{BASE}">Todas las ciudades</a></nav>
</div></header>
<main class="container">
{body}
</main>
<footer><div class="container">
<span>© 2026 Jesús Manzano</span>
<span class="links"><a href="/reposta/">La app</a><a href="{BASE}">Ciudades</a><a href="/reposta/privacy/">Política de privacidad</a></span>
</div></footer>
<p class="legal">Precios: <a href="https://geoportalgasolineras.es/">Geoportal de Gasolineras</a> del Ministerio para la Transición Ecológica y el Reto Demográfico. Reposta es una app independiente: no es una entidad pública ni está afiliada al Ministerio ni a ninguna marca de gasolineras. Google Play es una marca de Google LLC.</p>
</body>
</html>
'''


def crumbs(*items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": SITE + p} for i, (n, p) in enumerate(items, 1)]}


def station_item(s, fuel):
    brand = esc(tidy(s["brand"]) or "Gasolinera")
    maps = ""
    if s["lat"] and s["lon"]:
        maps = (f' <a href="https://www.google.com/maps/search/?api=1&amp;query={s["lat"]:.5f},{s["lon"]:.5f}"'
                f' target="_blank" rel="noopener noreferrer" aria-label="Ver {brand} en el mapa">Ver en el mapa</a>')
    return (f'<li><div><strong>{brand}</strong><span>{esc(tidy(s["address"]))}</span>'
            f'<small>{esc(hours(s["hours"]))}{maps}</small></div><b>{eur(s[fuel])}<i> €/l</i></b></li>')


def cents(diff):
    c = abs(diff) * 100
    text = f"{c:.1f}".replace(".", ",").removesuffix(",0")
    return f"{text} céntimo" + ("" if text == "1" else "s")


def fuel_section(city, fuel, anchor, title, phrase, prices, province_mean):
    ranked = sorted((s for s in city["stations"] if s[fuel]), key=lambda s: (s[fuel], plain(s["brand"]), plain(s["address"])))
    shown = ranked[:TOP]
    low, avg = prices[0], mean(prices)
    text = f"La media de {len(prices)} gasolineras es de <strong>{eur(avg)} €/l</strong>"
    diff = avg - province_mean
    if city["name"] == city["province"] or abs(diff) < 0.001:
        text += "."
    else:
        text += f", {cents(diff)} {'más' if diff > 0 else 'menos'} que en la provincia de {city['province']}."
    if avg - low >= 0.005:
        text += f" Llenar {TANK} litros en la más barata te ahorra <strong>{money((avg - low) * TANK)} €</strong> frente a la media."
    heading = f"{title}: las más baratas" if len(ranked) > TOP else f"{title}: de más barata a más cara"
    more = (f'<p class="more">Hay {len(ranked) - TOP} gasolineras más con {phrase.split(" ", 1)[1]} en {esc(city["name"])}. '
            f'Las tienes todas en el mapa de <a href="/reposta/">Reposta</a>.</p>') if len(ranked) > TOP else ""
    items = "\n".join(station_item(s, fuel) for s in shown)
    return f'''<section id="{anchor}">
<h2>{heading}</h2>
<p>{text}</p>
<ol class="stations">
{items}
</ol>
{more}
</section>'''


def city_page(city, updated, province_means):
    name, path = city["name"], f"{BASE}{city['slug']}/"
    fuels = [f for f in FUELS if city["prices"].get(f[0])]
    tiles = "".join(
        f'<a class="tile" href="#{anchor}"><span>{title} desde</span><strong>{eur(city["prices"][k][0])}</strong><span>€/l</span></a>'
        for k, anchor, title, _ in fuels)
    sections = [fuel_section(city, k, a, t, p, city["prices"][k], province_means[city["key"][0]][k]) for k, a, t, p in fuels]
    extra = []
    for k, title in EXTRA:
        best = min((s for s in city["stations"] if s[k]), key=lambda s: s[k], default=None)
        if best:
            extra.append(f'<tr><th scope="row">{title}</th><td>{esc(tidy(best["brand"]) or "Gasolinera")}<small>{esc(tidy(best["address"]))}</small></td><td>{eur(best[k])}&nbsp;€/l</td></tr>')
    extra = (f'<section><h2>Otros combustibles en {esc(name)}</h2><table><thead><tr><th scope="col">Combustible</th>'
             f'<th scope="col">La más barata</th><th scope="col">Precio</th></tr></thead><tbody>{"".join(extra)}</tbody></table></section>') if extra else ""
    nearby = "".join(
        f'<li><a href="{BASE}{c["slug"]}/">{esc(c["name"])}<span>{eur(c["prices"]["g95"][0])} €/l</span></a></li>' for c in city["nearby"])
    always = sum(hours(s["hours"]) == "Abierta 24 horas" for s in city["stations"])
    open_text = f" {always} abren las 24 horas." if always > 1 else ""
    lead = f"Precios publicados el <strong>{date_text(updated)}</strong> a las {updated:%H:%M} en {len(city['stations'])} gasolineras de {esc(name)}.{open_text}"
    description = (f"{' y '.join(f'{t.lower()} desde {eur(city['prices'][k][0])} €/l' for k, _, t, _ in fuels).capitalize()} en {name}. "
                   f"Las gasolineras más baratas a {updated.day} de {MONTHS[updated.month - 1]}, con dirección y horario.")
    where = "" if name == city["province"] else f'<a href="{BASE}#{slugify(city["province"])}">{esc(city["province"])}</a> › '
    body = f'''<p class="crumbs"><a href="/reposta/">Reposta</a> › <a href="{BASE}">Gasolineras baratas</a> › {where}{esc(name)}</p>
<h1>Gasolineras baratas en <span>{esc(name)}</span></h1>
<p class="lead">{lead}</p>
<div class="tiles">{tiles}</div>
{sections[0]}
<aside class="banner">
<h2>La más barata, estés donde estés</h2>
<p>Reposta te enseña estos precios en el mapa, calcula si compensa el desvío y te avisa cuando bajan. Gratis y sin registro.</p>
{play_button("city-" + city["slug"])}
</aside>
{chr(10).join(sections[1:])}
{extra}
<section><h2>Gasolina 95 cerca de {esc(name)}</h2>
<p>El precio más bajo en otras ciudades de alrededor.</p>
<ul class="towns">{nearby}</ul></section>
<section class="notes"><h2>Sobre estos precios</h2>
<p>Son los precios que cada gasolinera comunica al Ministerio, sin contar descuentos ni tarjetas de fidelización. Algunas estaciones, como las de Costco, pueden pedirte ser socio. Pueden cambiar durante el día, así que confirma siempre el precio en el surtidor. No incluimos las estaciones que llevan más de {MAX_PRICE_AGE.days} días sin actualizar el suyo.</p></section>'''
    ld = crumbs(("Reposta", "/reposta/"), ("Gasolineras baratas", BASE), (name, path))
    return shell(f"Gasolineras baratas en {name}: precios de hoy | Reposta", description, path, ld, body)


def index_page(all_cities, updated, spain):
    groups = {}
    for c in all_cities:
        groups.setdefault(c["province"], []).append(c)
    parts = []
    for province in sorted(groups, key=plain):
        links = "".join(f'<li><a href="{BASE}{c["slug"]}/">{esc(c["name"])}<span>{eur(c["prices"]["g95"][0])} €/l</span></a></li>'
                        for c in sorted(groups[province], key=lambda c: plain(c["name"])))
        parts.append(f'<section class="province" id="{slugify(province)}"><h2>{esc(province)}</h2><ul class="towns">{links}</ul></section>')
    body = f'''<p class="crumbs"><a href="/reposta/">Reposta</a> › Gasolineras baratas</p>
<h1>Gasolineras baratas <span>por ciudad</span></h1>
<p class="lead">El precio más bajo de la gasolina 95 en {len(all_cities)} ciudades, a <strong>{date_text(updated)}</strong>. La media en España es de {eur(spain["g95"])} €/l para la gasolina 95 y {eur(spain["diesel"])} €/l para el diésel.</p>
<p class="search" hidden><label for="q">Busca tu ciudad</label><input id="q" type="search" autocomplete="off"></p>
<p id="none" role="status"></p>
{chr(10).join(parts)}
<aside class="banner">
<h2>¿No está tu ciudad?</h2>
<p>La app Reposta tiene todas las gasolineras de España en el mapa. Gratis y sin registro.</p>
{play_button("city-index")}
</aside>
<script>
(function () {{
  var q = document.getElementById('q'), none = document.getElementById('none');
  var norm = function (s) {{ return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').toLowerCase().trim(); }};
  q.parentNode.hidden = false;
  q.addEventListener('input', function () {{
    var t = norm(q.value), any = false;
    document.querySelectorAll('.province').forEach(function (p) {{
      var all = norm(p.querySelector('h2').textContent).indexOf(t) >= 0, some = false;
      p.querySelectorAll('li').forEach(function (li) {{
        var hit = all || norm(li.querySelector('a').firstChild.data).indexOf(t) >= 0;
        li.hidden = !hit; some = some || hit;
      }});
      p.hidden = !some; any = any || some;
    }});
    none.textContent = any ? '' : 'No tenemos página de esa ciudad, pero sus gasolineras están en la app.';
  }});
}})();
</script>'''
    description = (f"Precio de la gasolina y el diésel en {len(all_cities)} ciudades de España, actualizado cada día. "
                   "Elige la tuya y mira qué gasolineras son las más baratas.")
    return shell("Gasolineras baratas por ciudad: precios de hoy | Reposta", description, BASE,
                 crumbs(("Reposta", "/reposta/"), ("Gasolineras baratas", BASE)), body)


CSS = """
main.container { width: min(820px, 100% - 2.5rem); }
main a { color: var(--accent); }
main section { padding: 2rem 0 0; }
h1 { font-size: clamp(2rem, 6vw, 3rem); margin: 0.75rem 0 1rem; text-wrap: balance; }
main h2 { font-size: 1.5rem; margin-bottom: 0.5rem; }
main p { margin: 0 0 1rem; }
.lead { font-size: 1.1rem; color: var(--muted); }
.crumbs { font-size: 0.85rem; color: var(--muted); margin: 0.5rem 0 0; }
.crumbs a { color: inherit; }
.tiles { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 0.75rem; }
main a.tile { background: var(--surface); border: 1px solid var(--border); border-radius: 20px; padding: 1rem 1.25rem; text-decoration: none; color: var(--muted); font-weight: 700; }
.tile span:first-child { display: block; }
.tile strong { font-size: 2.1rem; font-weight: 800; color: var(--text); margin-right: 0.35rem; font-variant-numeric: tabular-nums; }
.stations { list-style: none; counter-reset: n; margin: 0; padding: 0; background: var(--surface); border: 1px solid var(--border); border-radius: 20px; overflow: hidden; }
.stations li { counter-increment: n; display: flex; align-items: center; gap: 0.9rem; padding: 0.8rem 1.1rem; }
.stations li + li { border-top: 1px solid var(--border); }
.stations li::before { content: counter(n); flex: 0 0 1.9rem; height: 1.9rem; border-radius: 50%; display: grid; place-items: center; font-weight: 800; font-size: 0.9rem; background: var(--accent-soft); color: var(--accent); }
.stations li:first-child::before { background: var(--tangerine); color: #1c1917; }
.stations div { flex: 1; min-width: 0; line-height: 1.4; overflow-wrap: anywhere; }
.stations div > * { display: block; }
.stations span, .stations small { color: var(--muted); }
.stations small { font-size: 0.85rem; }
.stations small a { white-space: nowrap; display: inline-block; padding: 0.15rem 0.35rem; }
.stations b { font-size: 1.25rem; font-weight: 800; white-space: nowrap; font-variant-numeric: tabular-nums; }
.stations i { font-style: normal; font-size: 0.8rem; font-weight: 700; color: var(--muted); }
.more { margin-top: 0.8rem; color: var(--muted); }
main .banner { margin: 2.5rem 0 0.5rem; padding: 2rem 1.5rem; }
main .banner a { color: #fff; }
table { width: 100%; border-collapse: collapse; }
th, td { text-align: left; padding: 0.7rem 0.6rem 0.7rem 0; border-bottom: 1px solid var(--border); vertical-align: top; }
thead th { color: var(--muted); font-size: 0.85rem; }
td:last-child { font-weight: 800; padding-right: 0; font-variant-numeric: tabular-nums; }
td small { display: block; color: var(--muted); }
.towns { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 0.5rem; }
.towns a { display: flex; justify-content: space-between; align-items: center; gap: 0.75rem; min-height: 44px; padding: 0.45rem 1rem; background: var(--surface); border: 1px solid var(--border); border-radius: 14px; text-decoration: none; color: var(--text); font-weight: 700; line-height: 1.25; }
.towns a:hover { border-color: var(--accent); }
.towns span { color: var(--muted); white-space: nowrap; font-variant-numeric: tabular-nums; }
.search label { display: block; font-weight: 800; margin-bottom: 0.3rem; }
.search input { width: 100%; font: inherit; color: inherit; background: var(--surface); border: 1px solid var(--muted); border-radius: 14px; padding: 0.7rem 1rem; }
[hidden] { display: none !important; }
.notes p { color: var(--muted); }
h1 span { color: var(--accent); }
.legal a { color: inherit; }
"""


def main():
    source = pathlib.Path(sys.argv[1])
    try:
        from zoneinfo import ZoneInfo
        now = dt.datetime.now(ZoneInfo("Europe/Madrid")).replace(tzinfo=None)
    except ImportError:
        now = dt.datetime.now()
    sample = "--sample" in sys.argv  # a small file, to try the layout
    stations, updated, total = load(source, now)
    if total < MIN_STATIONS and not sample:
        sys.exit(f"Only {total} stations: the file looks incomplete, pages left as they were")

    by_town, by_province = {}, {}
    for s in stations:
        by_town.setdefault((plain(s["province"]), plain(s["town"])), []).append(s)
        by_province.setdefault(plain(s["province"]), []).append(s)
    averages = lambda group: {k: mean([s[k] for s in group if s[k]] or [0]) for k, *_ in FUELS}
    province_means = {p: averages(g) for p, g in by_province.items()}

    ready, skipped = [], []
    for c in cities():
        c["stations"] = [s for s in by_town.get(c["key"], []) if any(s[k] for k in ("g95", "g98", "diesel", "dieselp", "glp"))]
        c["prices"] = {k: sorted(s[k] for s in c["stations"] if s[k]) for k, *_ in FUELS}
        placed = [s for s in c["stations"] if s["lat"] and s["lon"]]
        if len(c["prices"]["g95"]) < 3 or not placed:
            skipped.append(c["name"])
            continue
        c["centre"] = (mean([s["lat"] for s in placed]), mean([s["lon"] for s in placed]))
        ready.append(c)
    if skipped:
        print("Not updated, too few prices:", ", ".join(skipped))
    if len(skipped) > 10 and not sample:
        sys.exit("Too many towns without prices: did the file change its town names? Pages left as they were")
    for c in ready:
        c["nearby"] = sorted((o for o in ready if o is not c), key=lambda o: distance(c["centre"], o["centre"]))[:6]

    out = ROOT / BASE.strip("/")
    out.mkdir(parents=True, exist_ok=True)
    (out / "style.css").write_text(landing.CSS + CSS, encoding="utf-8")
    for c in ready:
        (out / c["slug"]).mkdir(exist_ok=True)
        (out / c["slug"] / "index.html").write_text(city_page(c, updated, province_means), encoding="utf-8")
    (out / "index.html").write_text(index_page(ready, updated, averages(stations)), encoding="utf-8")
    pages = [BASE] + [f"{BASE}{c['slug']}/" for c in ready]
    (out / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{updated:%Y-%m-%d}</lastmod></url>\n" for p in pages)
        + "</urlset>\n", encoding="utf-8")
    print(f"wrote {len(ready)} towns, prices of {updated}")


if __name__ == "__main__":
    main()
