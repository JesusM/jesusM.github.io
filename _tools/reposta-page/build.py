#!/usr/bin/env python3
"""Builds the Reposta landing page: reposta/index.html (es) and reposta/en/index.html (en).

Edit the texts in es.json / en.json and the layout below, then run:
    python3 _tools/reposta-page/build.py
When the app is public on Google Play, set PLAY_LIVE = True and rebuild.
"""
import html, json, pathlib

PLAY_LIVE = True
ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
SITE = "https://jesusm.github.io"
PLAY = "https://play.google.com/store/apps/details?id=com.jesusm.fuelstations"

ICONS = {
    "map": "M20.5 3l-.16.03L15 5.1 9 3 3.36 4.9c-.21.07-.36.25-.36.48V20.5c0 .28.22.5.5.5l.16-.03L9 18.9l6 2.1 5.64-1.9c.21-.07.36-.25.36-.48V3.5c0-.28-.22-.5-.5-.5zM15 19l-6-2.11V5l6 2.11V19z",
    "star": "M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z",
    "list": "M3 13h2v-2H3v2zm0 4h2v-2H3v2zm0-8h2V7H3v2zm4 4h14v-2H7v2zm0 4h14v-2H7v2zM7 7v2h14V7H7z",
    "pump": "M19.77 7.23l.01-.01-3.72-3.72L15 4.56l2.11 2.11c-.94.36-1.61 1.26-1.61 2.33 0 1.38 1.12 2.5 2.5 2.5.36 0 .69-.08 1-.21v7.21c0 .55-.45 1-1 1s-1-.45-1-1V14c0-1.1-.9-2-2-2h-1V5c0-1.1-.9-2-2-2H6c-1.1 0-2 .9-2 2v16h10v-7.5h1.5v5c0 1.38 1.12 2.5 2.5 2.5s2.5-1.12 2.5-2.5V9c0-.69-.28-1.32-.73-1.77zM12 10H6V5h6v5zm6 0c-.55 0-1-.45-1-1s.45-1 1-1 1 .45 1 1-.45 1-1 1z",
    "filter": "M10 18h4v-2h-4v2zM3 6v2h18V6H3zm3 7h12v-2H6v2z",
    "bell": "M12 22c1.1 0 2-.9 2-2h-4c0 1.1.89 2 2 2zm6-6v-5c0-3.07-1.64-5.64-4.5-6.32V4c0-.83-.67-1.5-1.5-1.5s-1.5.67-1.5 1.5v.68C7.63 5.36 6 7.92 6 11v5l-2 2v1h16v-1l-2-2z",
    "check": "M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm-2 16l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z",
    "nav": "M21.71 11.29l-9-9a.996.996 0 0 0-1.41 0l-9 9a.996.996 0 0 0 0 1.41l9 9c.39.39 1.02.39 1.41 0l9-9a.996.996 0 0 0 0-1.41zM14 14.5V12h-4v3H8v-4c0-.55.45-1 1-1h5V7.5l3.5 3.5-3.5 3.5z",
    "offline": "M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM17 13l-5 5-5-5h3V9h4v4h3z",
}
PLAY_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4 3.5v17a1 1 0 0 0 1.5.86l14.2-8.5a1 1 0 0 0 0-1.72L5.5 2.64A1 1 0 0 0 4 3.5z"/></svg>'

CSS = """
        :root {
            color-scheme: light dark;
            --tangerine: #ff8a3d;
            --bg: #fffbf5; --surface: #ffffff; --text: #1c1917; --muted: #57534e;
            --accent: #0f766e; --accent-soft: rgba(15, 118, 110, 0.12);
            --border: rgba(28, 25, 23, 0.08);
            --shadow: 0 12px 40px rgba(120, 60, 20, 0.12);
        }
        @media (prefers-color-scheme: dark) {
            :root {
                --bg: #1a1714; --surface: #24201c; --text: #f5f0ea; --muted: #b5aea6;
                --accent: #2dd4bf; --accent-soft: rgba(45, 212, 191, 0.14);
                --border: rgba(255, 255, 255, 0.08);
                --shadow: 0 12px 40px rgba(0, 0, 0, 0.45);
            }
        }
        * { box-sizing: border-box; }
        html { scroll-behavior: smooth; }
        body { margin: 0; font-family: 'Nunito', system-ui, sans-serif; background: var(--bg); color: var(--text); line-height: 1.6; overflow-x: clip; }
        h1, h2, h3 { line-height: 1.15; margin: 0; font-weight: 800; }
        a { color: inherit; }
        .container { width: min(1100px, 100% - 2.5rem); margin: 0 auto; }
        .app-icon { display: block; border-radius: 28%; overflow: hidden; flex-shrink: 0; box-shadow: 0 10px 30px rgba(255, 138, 61, 0.4); }
        .app-icon img { display: block; width: 100%; height: 100%; }

        .topbar { padding: 1.25rem 0; }
        .topbar .container { display: flex; align-items: center; justify-content: space-between; }
        .brand { display: flex; align-items: center; gap: 0.75rem; text-decoration: none; font-weight: 800; font-size: 1.15rem; }
        .brand .app-icon { width: 40px; height: 40px; box-shadow: none; }
        .topbar nav a { text-decoration: none; color: var(--muted); font-weight: 700; font-size: 0.95rem; }
        .topbar nav a:hover { color: var(--accent); }

        .hero { position: relative; overflow: hidden; padding: 3rem 0 4rem; }
        .hero::before {
            content: ""; position: absolute; inset: -40% -10% auto auto;
            width: 70vw; height: 70vw; max-width: 900px; max-height: 900px;
            background: radial-gradient(circle, rgba(255, 138, 61, 0.25), transparent 65%); pointer-events: none;
        }
        .hero .container { position: relative; display: grid; grid-template-columns: 1.1fr 0.9fr; gap: 3rem; align-items: center; }
        .eyebrow { display: inline-flex; padding: 0.35rem 0.85rem; border-radius: 999px; background: var(--accent-soft); color: var(--accent); font-weight: 800; font-size: 0.85rem; margin-bottom: 1.25rem; }
        .hero h1 { font-size: clamp(2.3rem, 5vw, 3.6rem); margin-bottom: 1.25rem; }
        .hero h1 span { color: var(--tangerine); }
        .hero p.lead { font-size: 1.15rem; color: var(--muted); margin: 0 0 2rem; max-width: 34rem; }
        .cta { display: flex; align-items: center; gap: 1.25rem; flex-wrap: wrap; }
        .play-button {
            display: inline-flex; align-items: center; gap: 0.75rem;
            padding: 0.7rem 1.3rem 0.7rem 1rem; border-radius: 14px;
            background: #1c1917; color: #fff; text-decoration: none;
            box-shadow: 0 8px 24px rgba(28, 25, 23, 0.25); transition: transform 0.2s, box-shadow 0.2s;
        }
        a.play-button:hover { transform: translateY(-2px); box-shadow: 0 12px 28px rgba(28, 25, 23, 0.3); }
        .play-button svg { width: 28px; height: 28px; flex-shrink: 0; }
        .play-button span { display: flex; flex-direction: column; line-height: 1.15; text-align: left; }
        .play-button small { font-size: 0.7rem; letter-spacing: 0.04em; text-transform: uppercase; opacity: 0.8; }
        .play-button strong { font-size: 1.15rem; font-weight: 800; }
        .play-button.soon { cursor: default; }
        @media (prefers-color-scheme: dark) { .play-button { background: #f5f0ea; color: #1c1917; } }
        .cta .secondary { color: var(--muted); font-weight: 700; text-decoration: none; }
        .cta .secondary:hover { color: var(--accent); }
        .hero-art { position: relative; display: flex; justify-content: center; }
        .phone { width: min(300px, 80%); height: auto; border: 10px solid #1c1917; border-radius: 36px; background: #1c1917; box-shadow: var(--shadow); transform: rotate(3deg); }
        .hero-art .app-icon { position: absolute; width: 96px; height: 96px; left: 4%; bottom: 10%; transform: rotate(-8deg); }

        section { padding: 4rem 0; }
        .section-title { text-align: center; margin-bottom: 2.5rem; }
        .section-title h2 { font-size: clamp(1.7rem, 3.5vw, 2.3rem); margin-bottom: 0.6rem; }
        .section-title p { color: var(--muted); margin: 0; }

        .features { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.25rem; }
        .feature { background: var(--surface); border: 1px solid var(--border); border-radius: 20px; padding: 1.6rem; transition: transform 0.2s, box-shadow 0.2s; }
        .feature:hover { transform: translateY(-4px); box-shadow: var(--shadow); }
        .feature .icon { display: inline-flex; align-items: center; justify-content: center; width: 48px; height: 48px; border-radius: 14px; background: var(--tangerine); color: #1c1917; margin-bottom: 1rem; }
        .feature .icon svg { width: 26px; height: 26px; }
        .feature h3 { font-size: 1.15rem; margin-bottom: 0.4rem; }
        .feature p { margin: 0; color: var(--muted); font-size: 0.97rem; }

        .screens { display: flex; justify-content: center; gap: 1.5rem; flex-wrap: wrap; }
        .screens figure { margin: 0; width: min(230px, 100%); text-align: center; }
        .screens img { width: 100%; height: auto; border: 8px solid #1c1917; border-radius: 30px; background: #1c1917; box-shadow: var(--shadow); }
        .screens figcaption { margin-top: 0.75rem; color: var(--muted); font-size: 0.95rem; font-weight: 700; }

        .steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.25rem; counter-reset: step; }
        .step { position: relative; padding: 1.6rem 1.6rem 1.6rem 4.6rem; background: var(--surface); border: 1px solid var(--border); border-radius: 20px; }
        .step::before {
            counter-increment: step; content: counter(step);
            position: absolute; left: 1.4rem; top: 1.5rem; width: 2.2rem; height: 2.2rem; border-radius: 50%;
            display: grid; place-items: center; background: var(--tangerine); color: #1c1917; font-weight: 800;
        }
        .step h3 { font-size: 1.1rem; margin-bottom: 0.3rem; }
        .step p { margin: 0; color: var(--muted); font-size: 0.97rem; }

        .banner { background: var(--tangerine); color: #1c1917; border-radius: 28px; padding: 3rem 2rem; text-align: center; box-shadow: var(--shadow); }
        .banner h2 { font-size: clamp(1.6rem, 3.5vw, 2.2rem); margin-bottom: 0.6rem; }
        .banner p { margin: 0 0 1.5rem; }
        .banner .play-button { background: #1c1917; color: #fff; }

        .faq { max-width: 760px; margin: 0 auto; display: grid; gap: 0.75rem; }
        .faq details { background: var(--surface); border: 1px solid var(--border); border-radius: 16px; padding: 1rem 1.25rem; }
        .faq summary { cursor: pointer; font-weight: 800; }
        .faq details p { margin: 0.75rem 0 0; color: var(--muted); }
        .faq a { color: var(--accent); }

        .cities { display: flex; justify-content: center; flex-wrap: wrap; gap: 0.6rem; }
        .cities a { background: var(--surface); border: 1px solid var(--border); border-radius: 999px; padding: 0.55rem 1.1rem; text-decoration: none; font-weight: 700; }
        .cities a:hover { border-color: var(--accent); }
        .cities a.all { background: var(--accent-soft); color: var(--accent); }

        .languages { display: flex; justify-content: center; gap: 1rem; margin: 0 0 1rem; font-size: 0.85rem; }
        .languages a { color: var(--muted); text-decoration: none; }
        .languages a:hover, .languages a[aria-current] { color: var(--accent); }
        footer { padding: 2.5rem 0 3rem; color: var(--muted); font-size: 0.9rem; }
        footer .container { display: flex; justify-content: space-between; gap: 1rem; flex-wrap: wrap; }
        footer a { text-decoration: none; font-weight: 700; }
        footer a:hover { color: var(--accent); }
        footer .links { display: flex; gap: 1.25rem; }
        .legal { text-align: center; color: var(--muted); font-size: 0.75rem; margin: 0 0 2rem; padding: 0 1rem; }

        @media (max-width: 860px) {
            .hero { padding-top: 1.5rem; }
            .hero .container { grid-template-columns: 1fr; text-align: center; }
            .hero p.lead { margin-left: auto; margin-right: auto; }
            .cta { justify-content: center; }
            .features, .steps { grid-template-columns: 1fr; }
            .phone { transform: none; }
        }
        @media (prefers-reduced-motion: reduce) {
            html { scroll-behavior: auto; }
            .feature, .play-button { transition: none; }
        }
"""

def esc(s):
    return html.escape(s, quote=True)

def play_button(t, campaign):
    if PLAY_LIVE:
        href = esc(f"{PLAY}&referrer=utm_source%3Dwebsite%26utm_medium%3Dlanding%26utm_campaign%3D{campaign}")
        return (f'<a class="play-button" href="{href}" target="_blank" rel="noopener noreferrer">{PLAY_SVG}'
                f'<span><small>{t["play_small"]}</small><strong>Google Play</strong></span></a>')
    return (f'<span class="play-button soon">{PLAY_SVG}'
            f'<span><small>{t["soon_small"]}</small><strong>Google Play</strong></span></span>')

def page(lang, t, path, alt_path, alt_lang, alt_name, prefix):
    url = f"{SITE}{path}"
    features = "\n".join(
        f'''                <article class="feature">
                    <span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path fill="currentColor" d="{ICONS[f["icon"]]}"/></svg></span>
                    <h3>{f["title"]}</h3>
                    <p>{f["text"]}</p>
                </article>''' for f in t["features"])
    screens = "\n".join(
        f'''                <figure>
                    <img src="{prefix}img/{s["img"]}.jpg" alt="{esc(s["alt"])}" width="720" height="1422" loading="lazy">
                    <figcaption>{s["caption"]}</figcaption>
                </figure>''' for s in t["screens"])
    steps = "\n".join(
        f'''                <div class="step">
                    <h3>{s["title"]}</h3>
                    <p>{s["text"]}</p>
                </div>''' for s in t["steps"])
    faq = "\n".join(
        f'''                <details>
                    <summary>{q["q"]}</summary>
                    <p>{q["a"]}</p>
                </details>''' for q in t["faq"])
    cities = ""
    if "cities" in t:  # the town pages (_tools/reposta-cities) are only in Spanish
        links = "\n".join(f'                <a href="/reposta/gasolineras/{slug}/">{name}</a>' for slug, name in t["cities"].items())
        cities = f'''    <section id="ciudades">
        <div class="container">
            <div class="section-title">
                <h2>{t["cities_title"]}</h2>
                <p>{t["cities_sub"]}</p>
            </div>
            <div class="cities">
{links}
                <a class="all" href="/reposta/gasolineras/">{t["cities_all"]}</a>
            </div>
        </div>
    </section>

'''
    ld = {
        "@context": "https://schema.org", "@type": "MobileApplication",
        "name": "Reposta", "alternateName": t["store_title"], "description": t["description"],
        "operatingSystem": "Android", "applicationCategory": "TravelApplication",
        "url": url, "image": f"{SITE}/reposta/img/icon-512.png",
        "screenshot": [f"{SITE}/reposta/img/{s['img']}.jpg" for s in t["screens"]],
        "inLanguage": ["es", "en"], "countriesSupported": "ES",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
        "author": {"@type": "Person", "name": "Jesús Manzano", "url": f"{SITE}/"},
        "privacyPolicy": f"{SITE}/reposta/privacy/",
    }
    if PLAY_LIVE:
        ld["installUrl"] = PLAY
    play_meta = '\n    <meta name="google-play-app" content="app-id=com.jesusm.fuelstations">' if PLAY_LIVE else ""
    footer_play = (f'\n            <a href="{esc(PLAY)}&amp;referrer=utm_source%3Dwebsite%26utm_medium%3Dlanding%26utm_campaign%3Dfooter" target="_blank" rel="noopener noreferrer">Google Play</a>'
                   if PLAY_LIVE else "")
    return f'''<!DOCTYPE html>
<!-- Generated by _tools/reposta-page/build.py: edit the JSON there and rebuild. -->
<html lang="{lang}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{esc(t["title"])}</title>
    <meta name="description" content="{esc(t["description"])}">
    <link rel="canonical" href="{url}">
    <meta name="theme-color" content="#ff8a3d">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="Reposta">
    <meta property="og:locale" content="{t["og_locale"]}">
    <meta property="og:url" content="{url}">
    <meta property="og:title" content="{esc(t["og_title"])}">
    <meta property="og:description" content="{esc(t["description"])}">
    <meta property="og:image" content="{SITE}/reposta/img/share.jpg">
    <meta property="og:image:width" content="1024">
    <meta property="og:image:height" content="500">
    <meta property="og:image:alt" content="{esc(t["store_title"])}">
    <meta name="twitter:card" content="summary_large_image">{play_meta}
    <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=4)}
    </script>
    <link rel="alternate" hreflang="es" href="{SITE}/reposta/">
    <link rel="alternate" hreflang="en" href="{SITE}/reposta/en/">
    <link rel="alternate" hreflang="x-default" href="{SITE}/reposta/">
    <link rel="icon" type="image/png" href="{prefix}img/icon.png">
    <link rel="apple-touch-icon" href="{prefix}img/icon.png">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;700;800&display=swap" rel="stylesheet">
    <style>{CSS}    </style>
</head>
<body>
<header class="topbar">
    <div class="container">
        <a class="brand" href="./">
            <span class="app-icon"><img src="{prefix}img/icon.png" alt=""></span>
            Reposta
        </a>
        <nav><a href="/">{t["by"]}</a></nav>
    </div>
</header>

<main>
    <section class="hero">
        <div class="container">
            <div>
                <span class="eyebrow">{t["eyebrow"]}</span>
                <h1>{t["h1"]}</h1>
                <p class="lead">{t["lead"]}</p>
                <div class="cta">
                    {play_button(t, "hero")}
                    <a class="secondary" href="#features">{t["see_more"]} &darr;</a>
                </div>
            </div>
            <div class="hero-art">
                <img class="phone" src="{prefix}img/map.jpg" alt="{esc(t["screens"][0]["alt"])}" width="720" height="1422">
                <span class="app-icon"><img src="{prefix}img/icon.png" alt=""></span>
            </div>
        </div>
    </section>

    <section id="features">
        <div class="container">
            <div class="section-title">
                <h2>{t["features_title"]}</h2>
                <p>{t["features_sub"]}</p>
            </div>
            <div class="features">
{features}
            </div>
        </div>
    </section>

    <section>
        <div class="container">
            <div class="section-title">
                <h2>{t["screens_title"]}</h2>
                <p>{t["screens_sub"]}</p>
            </div>
            <div class="screens">
{screens}
            </div>
        </div>
    </section>

    <section>
        <div class="container">
            <div class="section-title"><h2>{t["steps_title"]}</h2></div>
            <div class="steps">
{steps}
            </div>
        </div>
    </section>

{cities}    <section id="faq">
        <div class="container">
            <div class="section-title"><h2>{t["faq_title"]}</h2></div>
            <div class="faq">
{faq}
            </div>
        </div>
    </section>

    <section>
        <div class="container">
            <div class="banner">
                <h2>{t["banner_title"]}</h2>
                <p>{t["banner_text"]}</p>
                {play_button(t, "banner")}
            </div>
        </div>
    </section>
</main>

<footer>
    <div class="container">
        <span>© 2026 Jesús Manzano</span>
        <span class="links">
            <a href="/">{t["portfolio"]}</a>{footer_play}
            <a href="/reposta/privacy/">{t["privacy"]}</a>
        </span>
    </div>
</footer>
<nav class="languages" aria-label="{t["languages"]}">
    <a href="/reposta/" hreflang="es" lang="es"{' aria-current="page"' if lang == "es" else ""}>Español</a>
    <a href="/reposta/en/" hreflang="en" lang="en"{' aria-current="page"' if lang == "en" else ""}>English</a>
</nav>
<p class="legal">{t["legal"]}</p>
</body>
</html>
'''

def main():
    for lang, out, prefix in (("es", "reposta/index.html", ""), ("en", "reposta/en/index.html", "../")):
        t = json.loads((HERE / f"{lang}.json").read_text(encoding="utf-8"))
        path = "/reposta/" if lang == "es" else "/reposta/en/"
        target = ROOT / out
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page(lang, t, path, None, None, None, prefix), encoding="utf-8")
        print("wrote", out)

if __name__ == "__main__":
    main()
