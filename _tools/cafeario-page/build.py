#!/usr/bin/env python3
"""Builds the Cafeario landing page: cafeario/index.html (en) and cafeario/es/index.html (es).

Edit the texts in es.json / en.json and the layout below, then run:
    python3 _tools/cafeario-page/build.py
When the app is public on Google Play, set PLAY_LIVE = True and rebuild.
"""
import html, json, pathlib

PLAY_LIVE = False
ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
SITE = "https://jesusm.github.io"
PLAY = "https://play.google.com/store/apps/details?id=com.jesusm.cafeario"
PRIVACY = "https://jesusm.github.io/cafeario/privacy/"

ICONS = {
    "map": "M20.5 3l-.16.03L15 5.1 9 3 3.36 4.9c-.21.07-.36.25-.36.48V20.5c0 .28.22.5.5.5l.16-.03L9 18.9l6 2.1 5.64-1.9c.21-.07.36-.25.36-.48V3.5c0-.28-.22-.5-.5-.5zM15 19l-6-2.11V5l6 2.11V19z",
    "cup": "M20 3H4v10c0 2.21 1.79 4 4 4h6c2.21 0 4-1.79 4-4v-3h2c1.11 0 2-.89 2-2V5c0-1.11-.89-2-2-2zm0 5h-2V5h2v3zM2 21h18v-2H2v2z",
    "timer": "M15 1H9v2h6V1zm-4 13h2V8h-2v6zm8.03-6.61l1.42-1.42c-.43-.51-.9-.99-1.41-1.41l-1.42 1.42C16.07 4.74 14.12 4 12 4c-4.97 0-9 4.03-9 9s4.02 9 9 9 9-4.03 9-9c0-2.12-.74-4.07-1.97-5.61zM12 20c-3.87 0-7-3.13-7-7s3.13-7 7-7 7 3.13 7 7-3.13 7-7 7z",
    "camera": "M9 2L7.17 4H4c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2h-3.17L15 2H9zm3 15c-2.76 0-5-2.24-5-5s2.24-5 5-5 5 2.24 5 5-2.24 5-5 5z",
    "moon": "M12 3a9 9 0 1 0 9 9c0-.46-.04-.92-.1-1.36a5.389 5.389 0 0 1-4.4 2.26 5.403 5.403 0 0 1-3.14-9.8c-.44-.06-.9-.1-1.36-.1z",
    "search": "M15.5 14h-.79l-.28-.27A6.471 6.471 0 0 0 16 9.5 6.5 6.5 0 1 0 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z",
    "edit": "M3 17.25V21h3.75L17.81 9.94l-3.75-3.75L3 17.25zM20.71 7.04a.996.996 0 0 0 0-1.41l-2.34-2.34a.996.996 0 0 0-1.41 0l-1.83 1.83 3.75 3.75 1.83-1.83z",
    "calendar": "M19 4h-1V2h-2v2H8V2H6v2H5c-1.11 0-1.99.9-1.99 2L3 20c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 16H5V10h14v10z",
    "chart": "M5 9.2h3V19H5V9.2zM10.6 5h2.8v14h-2.8V5zm5.6 8H19v6h-2.8v-6z",
    "share": "M18 16.08c-.76 0-1.44.3-1.96.77L8.91 12.7c.05-.23.09-.46.09-.7s-.04-.47-.09-.7l7.05-4.11c.54.5 1.25.81 2.04.81 1.66 0 3-1.34 3-3s-1.34-3-3-3-3 1.34-3 3c0 .24.04.47.09.7L8.04 9.81C7.5 9.31 6.79 9 6 9c-1.66 0-3 1.34-3 3s1.34 3 3 3c.79 0 1.5-.31 2.04-.81l7.12 4.16c-.05.21-.08.43-.08.65 0 1.61 1.31 2.92 2.92 2.92s2.92-1.31 2.92-2.92-1.31-2.92-2.92-2.92z",
    "lock": "M18 8h-1V6c0-2.76-2.24-5-5-5S7 3.24 7 6v2H6c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V10c0-1.1-.9-2-2-2zm-6 9c-1.1 0-2-.9-2-2s.9-2 2-2 2 .9 2 2-.9 2-2 2zm3.1-9H8.9V6c0-1.71 1.39-3.1 3.1-3.1 1.71 0 3.1 1.39 3.1 3.1v2z",
}

# The screenshots are drawn by the app's own screen tests, without a status bar. This colour fills that strip in the phone frame.
BAR = {"origins": "#a8222b", "brew": "#edcfa3", "discover-dark": "#151914"}
GROUND = "#e6ebdf"

PLAY_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4 3.5v17a1 1 0 0 0 1.5.86l14.2-8.5a1 1 0 0 0 0-1.72L5.5 2.64A1 1 0 0 0 4 3.5z"/></svg>'

CSS = """
        :root {
            color-scheme: light dark;
            --bg: #e6ebdf; --surface: #f8faf5; --text: #1e1a17; --muted: #565c50;
            --accent: #a8222b; --accent-soft: rgba(168, 34, 43, 0.1);
            --chip: #1e1a17; --on-chip: #f8faf5;
            --border: rgba(30, 26, 23, 0.1);
            --shadow: 0 12px 40px rgba(43, 90, 56, 0.16);
        }
        @media (prefers-color-scheme: dark) {
            :root {
                --bg: #171a15; --surface: #22261f; --text: #f2f5ec; --muted: #adb5a4;
                --accent: #e9b445; --accent-soft: rgba(233, 180, 69, 0.14);
                --chip: #f2f5ec; --on-chip: #171a15;
                --border: rgba(255, 255, 255, 0.08);
                --shadow: 0 12px 40px rgba(0, 0, 0, 0.5);
            }
        }
        * { box-sizing: border-box; }
        html { scroll-behavior: smooth; }
        body { margin: 0; font-family: 'Bricolage Grotesque', system-ui, sans-serif; background: var(--bg); color: var(--text); line-height: 1.6; overflow-x: clip; }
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

        .screens { display: flex; justify-content: center; gap: 1.5rem; flex-wrap: wrap; max-width: 760px; margin: 0 auto; }
        .screens figure { margin: 0; width: min(230px, 100%); text-align: center; }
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

        .looks { display: flex; justify-content: center; align-items: flex-end; gap: 2rem; flex-wrap: wrap; margin-top: 2.5rem; }
        .looks figure { margin: 0; text-align: center; width: min(230px, 100%); }
        .looks figure:first-child { width: min(720px, 100%); }
        .looks figcaption { margin-top: 0.75rem; color: var(--muted); font-size: 0.95rem; font-weight: 700; }
        .tablet { display: block; padding: 1.8%; border-radius: 22px; background: linear-gradient(145deg, #3a3b45, #101014 45%, #24252c); box-shadow: inset 0 0 0 1.5px rgba(255, 255, 255, 0.14), var(--shadow); }
        .tablet img { display: block; width: 100%; height: auto; border-radius: 10px; }

        .flavours { display: flex; flex-wrap: wrap; justify-content: center; gap: 0.7rem; list-style: none; margin: 0; padding: 0; }
        .flavours li { padding: 0.6rem 1.2rem; border-radius: 999px; font-weight: 700; font-size: 1.1rem; }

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
            .phone { transform: none; }
            .hero { padding-top: 1.5rem; }
            .hero .container { grid-template-columns: 1fr; text-align: center; }
            .hero p.lead { margin-left: auto; margin-right: auto; }
            .cta { justify-content: center; }
            .features, .steps { grid-template-columns: 1fr; }
           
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
                    <span class="device"><img src="{prefix}img/{lang}/{s["img"]}.jpg" style="--bar: {BAR.get(s["img"], GROUND)}" alt="{esc(s["alt"])}" width="720" height="1501" loading="lazy"></span>
                    <figcaption>{s["caption"]}</figcaption>
                </figure>''' for s in t["screens"])
    flavours = "\n".join(
        f'''                <li style="background: {f["bg"]}; color: {f["ink"]}">{f["name"]}</li>''' for f in t["flavours"])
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
        "name": "Cafeario", "alternateName": t["store_title"], "description": t["description"],
        "operatingSystem": "Android", "applicationCategory": "LifestyleApplication",
        "url": url, "image": f"{SITE}/cafeario/img/icon-512.png",
        "screenshot": [f"{SITE}/cafeario/img/{lang}/{s['img']}.jpg" for s in t["screens"]],
        "inLanguage": ["en", "es"],
        "author": {"@type": "Person", "name": "Jesús Manzano", "url": f"{SITE}/"},
        "privacyPolicy": PRIVACY,
    }
    if PLAY_LIVE:
        ld["installUrl"] = PLAY
    play_meta = '\n    <meta name="google-play-app" content="app-id=com.jesusm.cafeario">' if PLAY_LIVE else ""
    footer_play = (f'\n            <a href="{esc(PLAY)}&amp;referrer=utm_source%3Dwebsite%26utm_medium%3Dlanding%26utm_campaign%3Dfooter" target="_blank" rel="noopener noreferrer">Google Play</a>'
                   if PLAY_LIVE else "")
    return f'''<!DOCTYPE html>
<!-- Generated by _tools/cafeario-page/build.py: edit the JSON there and rebuild. -->
<html lang="{lang}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{esc(t["title"])}</title>
    <meta name="description" content="{esc(t["description"])}">
    <link rel="canonical" href="{url}">
    <meta name="theme-color" content="#a8222b">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="Cafeario">
    <meta property="og:locale" content="{t["og_locale"]}">
    <meta property="og:url" content="{url}">
    <meta property="og:title" content="{esc(t["og_title"])}">
    <meta property="og:description" content="{esc(t["description"])}">
    <meta property="og:image" content="{SITE}/cafeario/img/share.jpg">
    <meta property="og:image:width" content="1024">
    <meta property="og:image:height" content="500">
    <meta property="og:image:alt" content="{esc(t["store_title"])}">
    <meta name="twitter:card" content="summary_large_image">{play_meta}
    <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=4)}
    </script>
    <link rel="alternate" hreflang="en" href="{SITE}/cafeario/">
    <link rel="alternate" hreflang="es" href="{SITE}/cafeario/es/">
    <link rel="alternate" hreflang="x-default" href="{SITE}/cafeario/">
    <link rel="icon" type="image/png" href="{prefix}img/icon.png">
    <link rel="apple-touch-icon" href="{prefix}img/icon.png">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@400;600;700;800&display=swap" rel="stylesheet">
    <style>{CSS}    </style>
</head>
<body>
<header class="topbar">
    <div class="container">
        <a class="brand" href="./">
            <span class="app-icon"><img src="{prefix}img/icon.png" alt=""></span>
            Cafeario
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
                <span class="device phone"><img src="{prefix}img/{lang}/discover.jpg" style="--bar: {GROUND}" alt="{esc(t["screens"][0]["alt"])}" width="720" height="1501"></span>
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
            <div class="looks">
                <figure>
                    <span class="tablet"><img src="{prefix}img/{lang}/tablet.jpg" alt="{esc(t["tablet"]["alt"])}" width="1280" height="800" loading="lazy"></span>
                    <figcaption>{t["tablet"]["caption"]}</figcaption>
                </figure>
                <figure>
                    <span class="device"><img src="{prefix}img/{lang}/discover-dark.jpg" style="--bar: {BAR["discover-dark"]}" alt="{esc(t["dark"]["alt"])}" width="720" height="1501" loading="lazy"></span>
                    <figcaption>{t["dark"]["caption"]}</figcaption>
                </figure>
            </div>
        </div>
    </section>

    <section>
        <div class="container">
            <div class="section-title">
                <h2>{t["flavours_title"]}</h2>
                <p>{t["flavours_sub"]}</p>
            </div>
            <ul class="flavours">
{flavours}
            </ul>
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
    <a href="/cafeario/" hreflang="en" lang="en"{' aria-current="page"' if lang == "en" else ""}>English</a>
    <a href="/cafeario/es/" hreflang="es" lang="es"{' aria-current="page"' if lang == "es" else ""}>Español</a>
</nav>
<p class="legal">{t["legal"]}</p>
</body>
</html>
'''

def main():
    for lang, out, prefix in (("en", "cafeario/index.html", ""), ("es", "cafeario/es/index.html", "../")):
        t = json.loads((HERE / f"{lang}.json").read_text(encoding="utf-8"))
        path = "/cafeario/" if lang == "en" else "/cafeario/es/"
        target = ROOT / out
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page(lang, t, path, None, None, None, prefix), encoding="utf-8")
        print("wrote", out)

if __name__ == "__main__":
    main()
