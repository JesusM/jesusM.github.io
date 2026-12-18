#!/usr/bin/env python3
"""Builds the VolController landing page: volcontroller/index.html (en) and volcontroller/es/index.html (es).

Edit the texts in es.json / en.json and the layout below, then run:
    python3 _tools/volcontroller-page/build.py
When the app is public on Google Play, set PLAY_LIVE = True and rebuild.
"""
import html, json, pathlib

PLAY_LIVE = False
ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
SITE = "https://jesusm.github.io"
PLAY = "https://play.google.com/store/apps/details?id=com.jesusm.volcontroller"
PRIVACY = "https://jesusm.github.io/volvo-oauth-redirect/terms/#privacy"

ICONS = {
    "car": "M18.92 6.01C18.72 5.42 18.16 5 17.5 5h-11c-.66 0-1.21.42-1.42 1.01L3 12v8c0 .55.45 1 1 1h1c.55 0 1-.45 1-1v-1h12v1c0 .55.45 1 1 1h1c.55 0 1-.45 1-1v-8l-2.08-5.99zM6.5 16c-.83 0-1.5-.67-1.5-1.5S5.67 13 6.5 13s1.5.67 1.5 1.5S7.33 16 6.5 16zm11 0c-.83 0-1.5-.67-1.5-1.5s.67-1.5 1.5-1.5 1.5.67 1.5 1.5-.67 1.5-1.5 1.5zM5 11l1.5-4.5h11L19 11H5z",
    "lock": "M18 8h-1V6c0-2.76-2.24-5-5-5S7 3.24 7 6v2H6c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V10c0-1.1-.9-2-2-2zm-6 9c-1.1 0-2-.9-2-2s.9-2 2-2 2 .9 2 2-.9 2-2 2zm3.1-9H8.9V6c0-1.71 1.39-3.1 3.1-3.1 1.71 0 3.1 1.39 3.1 3.1v2z",
    "chat": "M20 2H4c-1.1 0-1.99.9-1.99 2L2 22l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zM9 11H7V9h2v2zm4 0h-2V9h2v2zm4 0h-2V9h2v2z",
    "clock": "M11.99 2C6.47 2 2 6.48 2 12s4.47 10 9.99 10C17.52 22 22 17.52 22 12S17.52 2 11.99 2zM12 20c-4.42 0-8-3.58-8-8s3.58-8 8-8 8 3.58 8 8-3.58 8-8 8zm.5-13H11v6l5.25 3.15.75-1.23-4.5-2.67z",
    "route": "M19 15.18V7c0-2.21-1.79-4-4-4s-4 1.79-4 4v10c0 1.1-.9 2-2 2s-2-.9-2-2V8.82C8.16 8.4 9 7.3 9 6c0-1.66-1.34-3-3-3S3 4.34 3 6c0 1.3.84 2.4 2 2.82V17c0 2.21 1.79 4 4 4s4-1.79 4-4V7c0-1.1.9-2 2-2s2 .9 2 2v8.18c-1.16.41-2 1.51-2 2.82 0 1.66 1.34 3 3 3s3-1.34 3-3c0-1.3-.84-2.4-2-2.82z",
    "bell": "M12 22c1.1 0 2-.9 2-2h-4c0 1.1.89 2 2 2zm6-6v-5c0-3.07-1.64-5.64-4.5-6.32V4c0-.83-.67-1.5-1.5-1.5s-1.5.67-1.5 1.5v.68C7.63 5.36 6 7.92 6 11v5l-2 2v1h16v-1l-2-2z",
    "bolt": "M7 2v11h3v9l7-12h-4l4-8z",
    "pump": "M19.77 7.23l.01-.01-3.72-3.72L15 4.56l2.11 2.11c-.94.36-1.61 1.26-1.61 2.33 0 1.38 1.12 2.5 2.5 2.5.36 0 .69-.08 1-.21v7.21c0 .55-.45 1-1 1s-1-.45-1-1V14c0-1.1-.9-2-2-2h-1V5c0-1.1-.9-2-2-2H6c-1.1 0-2 .9-2 2v16h10v-7.5h1.5v5c0 1.38 1.12 2.5 2.5 2.5s2.5-1.12 2.5-2.5V9c0-.69-.28-1.32-.73-1.77zM12 10H6V5h6v5zm6 0c-.55 0-1-.45-1-1s.45-1 1-1 1 .45 1 1-.45 1-1 1z",
    "widgets": "M13 13v8h8v-8h-8zM3 21h8v-8H3v8zM3 3v8h8V3H3zm13.66-1.31L11 7.34 16.66 13l5.66-5.66-5.66-5.65z",
}
# Top colour of each screenshot: fills the status bar strip above it in the phone frame.
BAR = {"car-light": "#f7f7f5", "car-dark": "#121212", "trips": "#f7f7f5", "fuel": "#ffffff", "schedules": "#f7f7f5", "charging": "#f7f7f5"}
PLAY_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4 3.5v17a1 1 0 0 0 1.5.86l14.2-8.5a1 1 0 0 0 0-1.72L5.5 2.64A1 1 0 0 0 4 3.5z"/></svg>'

CSS = """
        :root {
            color-scheme: light dark;
            --ink: #141414; --paper: #f7f7f5;
            --bg: #f7f7f5; --surface: #ffffff; --text: #141414; --muted: #5e5e5a;
            --accent: #1a5fa8; --accent-soft: rgba(26, 95, 168, 0.1);
            --chip: #141414; --on-chip: #f7f7f5;
            --border: rgba(20, 20, 20, 0.08);
            --shadow: 0 12px 40px rgba(20, 20, 20, 0.12);
        }
        @media (prefers-color-scheme: dark) {
            :root {
                --bg: #121212; --surface: #1c1c1c; --text: #f2f2ef; --muted: #a8a8a3;
                --accent: #7fb2ea; --accent-soft: rgba(127, 178, 234, 0.14);
                --chip: #f2f2ef; --on-chip: #121212;
                --border: rgba(255, 255, 255, 0.08);
                --shadow: 0 12px 40px rgba(0, 0, 0, 0.5);
            }
        }
        * { box-sizing: border-box; }
        html { scroll-behavior: smooth; }
        body { margin: 0; font-family: 'Albert Sans', system-ui, sans-serif; background: var(--bg); color: var(--text); line-height: 1.6; overflow-x: clip; }
        h1, h2, h3 { line-height: 1.15; margin: 0; font-weight: 700; }
        a { color: inherit; }
        .container { width: min(1100px, 100% - 2.5rem); margin: 0 auto; }
        .app-icon { display: block; border-radius: 28%; overflow: hidden; flex-shrink: 0; box-shadow: 0 10px 30px rgba(20, 20, 20, 0.25); border: 1px solid var(--border); }
        .app-icon img { display: block; width: 100%; height: 100%; }

        .topbar { padding: 1.25rem 0; }
        .topbar .container { display: flex; align-items: center; justify-content: space-between; }
        .brand { display: flex; align-items: center; gap: 0.75rem; text-decoration: none; font-weight: 700; font-size: 1.15rem; }
        .brand .app-icon { width: 40px; height: 40px; box-shadow: none; }
        .topbar nav a { text-decoration: none; color: var(--muted); font-weight: 700; font-size: 0.95rem; }
        .topbar nav a:hover { color: var(--accent); }

        .hero { position: relative; overflow: hidden; padding: 3rem 0 4rem; }
        .hero::before {
            content: ""; position: absolute; inset: -40% -10% auto auto;
            width: 70vw; height: 70vw; max-width: 900px; max-height: 900px;
            background: radial-gradient(circle, var(--accent-soft), transparent 65%); pointer-events: none;
        }
        .hero .container { position: relative; display: grid; grid-template-columns: 1.1fr 0.9fr; gap: 3rem; align-items: center; }
        .eyebrow { display: inline-flex; padding: 0.35rem 0.85rem; border-radius: 999px; background: var(--accent-soft); color: var(--accent); font-weight: 700; font-size: 0.85rem; margin-bottom: 1.25rem; }
        .hero h1 { font-size: clamp(2.3rem, 5vw, 3.6rem); margin-bottom: 1.25rem; }
        .hero h1 span { color: var(--accent); }
        .hero p.lead { font-size: 1.15rem; color: var(--muted); margin: 0 0 2rem; max-width: 34rem; }
        .cta { display: flex; align-items: center; gap: 1.25rem; flex-wrap: wrap; }
        .play-button {
            display: inline-flex; align-items: center; gap: 0.75rem;
            padding: 0.7rem 1.3rem 0.7rem 1rem; border-radius: 14px;
            background: var(--chip); color: var(--on-chip); text-decoration: none;
            box-shadow: 0 8px 24px rgba(20, 20, 20, 0.25); transition: transform 0.2s, box-shadow 0.2s;
        }
        a.play-button:hover { transform: translateY(-2px); box-shadow: 0 12px 28px rgba(20, 20, 20, 0.3); }
        .play-button svg { width: 28px; height: 28px; flex-shrink: 0; }
        .play-button span { display: flex; flex-direction: column; line-height: 1.15; text-align: left; }
        .play-button small { font-size: 0.7rem; letter-spacing: 0.04em; text-transform: uppercase; opacity: 0.8; }
        .play-button strong { font-size: 1.15rem; font-weight: 700; }
        .play-button.soon { cursor: default; }
        .cta .secondary { color: var(--muted); font-weight: 700; text-decoration: none; }
        .cta .secondary:hover { color: var(--accent); }
        .hero-art { position: relative; display: flex; justify-content: center; }
        .phone { width: min(300px, 80%); transform: rotate(3deg); }
        .hero-art .app-icon { position: absolute; width: 96px; height: 96px; left: 4%; bottom: 10%; transform: rotate(-8deg); }

        section { padding: 4rem 0; }
        .section-title { text-align: center; margin-bottom: 2.5rem; }
        .section-title h2 { font-size: clamp(1.7rem, 3.5vw, 2.3rem); margin-bottom: 0.6rem; }
        .section-title p { color: var(--muted); margin: 0; }

        .features { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.25rem; }
        .feature { background: var(--surface); border: 1px solid var(--border); border-radius: 20px; padding: 1.6rem; transition: transform 0.2s, box-shadow 0.2s; }
        .feature:hover { transform: translateY(-4px); box-shadow: var(--shadow); }
        .feature .icon { display: inline-flex; align-items: center; justify-content: center; width: 48px; height: 48px; border-radius: 14px; background: var(--chip); color: var(--on-chip); margin-bottom: 1rem; }
        .feature .icon svg { width: 26px; height: 26px; }
        .feature h3 { font-size: 1.15rem; margin-bottom: 0.4rem; }
        .feature p { margin: 0; color: var(--muted); font-size: 0.97rem; }

        .screens { display: flex; justify-content: center; gap: 1.5rem; flex-wrap: wrap; }
        .screens figure { margin: 0; width: min(196px, 100%); text-align: center; }
        /* Phone frame around screenshots: bezel, punch-hole camera and side keys (as on the Passes Reader page) */
        .device {
            position: relative; display: block; padding: 3.5%;
            border-radius: 13% / 7%;
            background: linear-gradient(145deg, #3a3b45, #101014 45%, #24252c);
            box-shadow: inset 0 0 0 1.5px rgba(255, 255, 255, 0.14), inset 0 0 0 3px #08080a, var(--shadow);
        }
        .device img {
            display: block; width: 100%; height: auto; border-radius: 9.5% / 5.2%;
            /* status bar strip in the screenshot's own top colour, where the camera sits */
            padding-top: 8%; background: var(--bar, #f7f7f5);
        }
        .device::after {
            content: ""; position: absolute; top: 3.1%; left: 50%;
            width: 4.2%; aspect-ratio: 1; transform: translateX(-50%);
            border-radius: 50%; background: #0b0b0e; box-shadow: 0 0 0 2px rgba(255, 255, 255, 0.08);
        }
        .device::before {
            content: ""; position: absolute; right: -1.2%; top: 20%;
            width: 1.4%; height: 22%; border-radius: 0 3px 3px 0;
            /* power key, gap, volume rocker */
            background: linear-gradient(#2a2b32 0 30%, transparent 30% 42%, #2a2b32 42% 100%);
        }
        .screens figcaption { margin-top: 0.75rem; color: var(--muted); font-size: 0.95rem; font-weight: 700; }

        .steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.25rem; counter-reset: step; }
        .step { position: relative; padding: 1.6rem 1.6rem 1.6rem 4.6rem; background: var(--surface); border: 1px solid var(--border); border-radius: 20px; }
        .step::before {
            counter-increment: step; content: counter(step);
            position: absolute; left: 1.4rem; top: 1.5rem; width: 2.2rem; height: 2.2rem; border-radius: 50%;
            display: grid; place-items: center; background: var(--chip); color: var(--on-chip); font-weight: 700;
        }
        .step h3 { font-size: 1.1rem; margin-bottom: 0.3rem; }
        .step p { margin: 0; color: var(--muted); font-size: 0.97rem; }

        .banner { background: var(--chip); color: var(--on-chip); border-radius: 28px; padding: 3rem 2rem; text-align: center; box-shadow: var(--shadow); }
        .banner h2 { font-size: clamp(1.6rem, 3.5vw, 2.2rem); margin-bottom: 0.6rem; }
        .banner p { margin: 0 0 1.5rem; opacity: 0.85; }
        .banner .play-button { background: var(--on-chip); color: var(--chip); box-shadow: none; }

        .faq { max-width: 760px; margin: 0 auto; display: grid; gap: 0.75rem; }
        .faq details { background: var(--surface); border: 1px solid var(--border); border-radius: 16px; padding: 1rem 1.25rem; }
        .faq summary { cursor: pointer; font-weight: 700; }
        .faq details p { margin: 0.75rem 0 0; color: var(--muted); }
        .faq a { color: var(--accent); }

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
                    <span class="device"><img src="{prefix}img/{s["img"]}.jpg" style="--bar: {BAR[s["img"]]}" alt="{esc(s["alt"])}" width="720" height="1559" loading="lazy"></span>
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
    ld = {
        "@context": "https://schema.org", "@type": "MobileApplication",
        "name": "VolController", "alternateName": t["store_title"], "description": t["description"],
        "operatingSystem": "Android", "applicationCategory": "UtilitiesApplication",
        "url": url, "image": f"{SITE}/volcontroller/img/icon-512.png",
        "screenshot": [f"{SITE}/volcontroller/img/{s['img']}.jpg" for s in t["screens"]],
        "inLanguage": ["en", "es", "de", "fr", "sv"],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
        "author": {"@type": "Person", "name": "Jesús Manzano", "url": f"{SITE}/"},
        "privacyPolicy": PRIVACY,
    }
    if PLAY_LIVE:
        ld["installUrl"] = PLAY
    play_meta = '\n    <meta name="google-play-app" content="app-id=com.jesusm.volcontroller">' if PLAY_LIVE else ""
    footer_play = (f'\n            <a href="{esc(PLAY)}&amp;referrer=utm_source%3Dwebsite%26utm_medium%3Dlanding%26utm_campaign%3Dfooter" target="_blank" rel="noopener noreferrer">Google Play</a>'
                   if PLAY_LIVE else "")
    return f'''<!DOCTYPE html>
<!-- Generated by _tools/volcontroller-page/build.py: edit the JSON there and rebuild. -->
<html lang="{lang}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{esc(t["title"])}</title>
    <meta name="description" content="{esc(t["description"])}">
    <link rel="canonical" href="{url}">
    <meta name="theme-color" content="#141414">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="VolController">
    <meta property="og:locale" content="{t["og_locale"]}">
    <meta property="og:url" content="{url}">
    <meta property="og:title" content="{esc(t["og_title"])}">
    <meta property="og:description" content="{esc(t["description"])}">
    <meta property="og:image" content="{SITE}/volcontroller/img/car-light.jpg">
    <meta property="og:image:alt" content="{esc(t["screens"][0]["alt"])}">
    <meta name="twitter:card" content="summary_large_image">{play_meta}
    <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=4)}
    </script>
    <link rel="alternate" hreflang="en" href="{SITE}/volcontroller/">
    <link rel="alternate" hreflang="es" href="{SITE}/volcontroller/es/">
    <link rel="alternate" hreflang="x-default" href="{SITE}/volcontroller/">
    <link rel="icon" type="image/png" href="{prefix}img/icon.png">
    <link rel="apple-touch-icon" href="{prefix}img/icon.png">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Albert+Sans:wght@400;600;700&display=swap" rel="stylesheet">
    <style>{CSS}    </style>
</head>
<body>
<header class="topbar">
    <div class="container">
        <a class="brand" href="./">
            <span class="app-icon"><img src="{prefix}img/icon.png" alt=""></span>
            VolController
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
                <span class="device phone"><img src="{prefix}img/car-light.jpg" style="--bar: {BAR["car-light"]}" alt="{esc(t["screens"][0]["alt"])}" width="720" height="1559"></span>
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

    <section id="faq">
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
            <a href="{PRIVACY}">{t["privacy"]}</a>
        </span>
    </div>
</footer>
<nav class="languages" aria-label="{t["languages"]}">
    <a href="/volcontroller/" hreflang="en" lang="en"{' aria-current="page"' if lang == "en" else ""}>English</a>
    <a href="/volcontroller/es/" hreflang="es" lang="es"{' aria-current="page"' if lang == "es" else ""}>Español</a>
</nav>
<p class="legal">{t["legal"]}</p>
</body>
</html>
'''

def main():
    for lang, out, prefix in (("en", "volcontroller/index.html", ""), ("es", "volcontroller/es/index.html", "../")):
        t = json.loads((HERE / f"{lang}.json").read_text(encoding="utf-8"))
        path = "/volcontroller/" if lang == "en" else "/volcontroller/es/"
        target = ROOT / out
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page(lang, t, path, None, None, None, prefix), encoding="utf-8")
        print("wrote", out)

if __name__ == "__main__":
    main()
