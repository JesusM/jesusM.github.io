#!/usr/bin/env python3
"""Builds the Outsize landing page: outsize/index.html (es) and outsize/en/index.html (en).

Edit the texts in es.json / en.json and the layout below, then run:
    python3 _tools/outsize-page/build.py
The app is on Google Play in Spain only. If it opens to more countries, update countriesSupported here
and "eyebrow", "description", "banner_text_live" and the first FAQ answer in the JSON files, and rebuild.
"""
import html, json, pathlib

PLAY_LIVE = True
ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
SITE = "https://jesusm.github.io"
PLAY = "https://play.google.com/store/apps/details?id=com.jesusm.outsize"

ICONS = {
    "mountain": "M1 20L9 6l4.2 7.2L15.5 9.500 23 20z",
    "river": "M2 9c3.500-4 6.500-4 10 0s6.500 4 10 0v4c-3.500 4-6.500 4-10 0s-6.500-4-10 0zM2 17c3.500-4 6.500-4 10 0s6.500 4 10 0v2.500c-3.500 4-6.500 4-10 0s-6.500-4-10 0z",
    "island": "M11 13c0-2.500.3-4.300 1-6-2-.8-4-.2-5.500 1.500C6.700 5.700 8.800 4 11.500 4.500 12.700 2.700 15 2.200 17 3c-1.700.4-2.800 1.200-3.300 2.300C16 5.300 18 7 18 9.500c-1.300-1.500-2.800-2.200-4.300-2.200-.6 1.700-.8 3.500-.7 5.700 3.600.3 6.400 1.800 7.500 4h-17c1.100-2.200 3.900-3.700 7.500-4zM2 19h20v2H2z",
    "province": "M20.5 3l-.16.03L15 5.100 9 3 3.360 4.900c-.21.07-.36.25-.36.48V20.500c0 .28.22.5.5.5l.16-.03L9 18.900l6 2.100 5.640-1.900c.21-.07.36-.25.36-.48V3.500c0-.28-.22-.5-.5-.5zM15 19l-6-2.110V5l6 2.110V19z",
    "stadium": "M12 5C6.500 5 2 7 2 9.500V19h4v-4h3v4h6v-4h3v4h4V9.500C22 7 17.500 5 12 5zm0 6.500c-3.900 0-7-.9-7-2s3.100-2 7-2 7 .9 7 2-3.100 2-7 2z",
    "landmark": "M12 2L2 7.500V10h20V7.500zM4 11.500h3V18H4zm6.500 0h3V18h-3zm6.500 0h3V18h-3zM2 19.500h20V22H2z",
    "city": "M15 11V5l-3-3-3 3v2H3v14h18V11h-6zm-8 8H5v-2h2v2zm0-4H5v-2h2v2zm0-4H5V9h2v2zm6 8h-2v-2h2v2zm0-4h-2v-2h2v2zm0-4h-2V9h2v2zm0-4h-2V5h2v2zm6 12h-2v-2h2v2zm0-4h-2v-2h2v2z",
    "people": "M16 11c1.660 0 2.990-1.340 2.990-3S17.660 5 16 5s-3 1.340-3 3 1.340 3 3 3zm-8 0c1.660 0 2.990-1.340 2.990-3S9.660 5 8 5 5 6.340 5 8s1.340 3 3 3zm0 2c-2.330 0-7 1.170-7 3.500V19h14v-2.500C15 14.170 10.330 13 8 13zm8 0c-.29 0-.62.02-.97.05 1.160.84 1.970 1.970 1.970 3.450V19h6v-2.500c0-2.330-4.670-3.500-7-3.500z",
    "altitude": "M2 21l7-10h6l7 10zM8 9V4.500h2.500V2h3v2.500H16V9z",
    "rain": "M18.500 8A6 6 0 0 0 7.200 6.300 4.500 4.500 0 0 0 6.500 15h12a3.500 3.500 0 0 0 0-7zM7.500 17h2.200L8.200 21.500H6zM12 17h2.200l-1.500 4.500h-2.200zM16.500 17h2.200l-1.500 4.500H15z",
    "club": "M11 2.400v19.200C6.900 19.700 4 15.700 4 11V5zM13 2.400L20 5v6c0 4.700-2.900 8.700-7 10.600z",
    "star": "M12 2l3 6.900 7.500.7-5.700 5 1.700 7.400-6.500-3.900L5.500 22l1.700-7.400-5.700-5 7.500-.7z",
    "film": "M3 11h18v10H3zM2.700 8.800L19.900 4.200l.8 2.900L3.500 11.700z",
    "tv": "M7.700 2.300L12 6.600l4.300-4.300 1.400 1.400L14.400 7H22v13H2V7h7.600L6.300 3.700zM4 9v9h16V9z",
    "bag": "M8 8V6a4 4 0 0 1 8 0v2h4l1 14H3L4 8zm2 0h4V6a2 2 0 0 0-4 0z",
    "bulb": "M12 2a7 7 0 0 0-4 12.700V17h8v-2.300A7 7 0 0 0 12 2zM8 18.500h8V20H8zM9.500 21.200h5V22.500h-5z",
    "food": "M12 8c-2-1.700-8-1.500-8 5 0 5 3.500 9 6 9 1 0 1.300-.5 2-.5s1 .5 2 .5c2.500 0 6-4 6-9 0-6.500-6-6.700-8-5zM12 7c0-3 1.500-5 4.500-5 0 3-1.500 5-4.500 5z",
    "paw": "M12 11c3 0 6 3.500 6 6.500S15.500 21 12 21s-6-.5-6-3.500S9 11 12 11zM2 11a2 2.600 0 1 0 4 0 2 2.600 0 1 0-4 0zM6.300 6a2.200 3 0 1 0 4.400 0 2.200 3 0 1 0-4.400 0zM13.300 6a2.200 3 0 1 0 4.400 0 2.200 3 0 1 0-4.400 0zM18 11a2 2.600 0 1 0 4 0 2 2.600 0 1 0-4 0z",
}
PLAY_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4 3.5v17a1 1 0 0 0 1.5.86l14.2-8.5a1 1 0 0 0 0-1.72L5.5 2.64A1 1 0 0 0 4 3.5z"/></svg>'

# Colours and fonts are the game's own (GameColors and AppTheme in the app).
CSS = """
        :root {
            color-scheme: light dark;
            --coral: #ff6a45; --coral-deep: #d9472a; --on-coral: #2b0c04;
            --teal: #0d5a5e; --teal-deep: #08403f; --on-teal: #f1fff6;
            --yellow: #ffd94a; --ink: #1d1a10;
            --bg: #fffbf5; --surface: #ffffff; --text: #1c1917; --muted: #57534e; --accent: #0d5a5e;
            --border: rgba(28, 25, 23, 0.1);
        }
        @media (prefers-color-scheme: dark) {
            :root {
                --bg: #1a1714; --surface: #24201c; --text: #f5f0ea; --muted: #b5aea6; --accent: #5cc8c4;
                --border: rgba(255, 255, 255, 0.1);
            }
        }
        * { box-sizing: border-box; }
        html { scroll-behavior: smooth; }
        body { margin: 0; font-family: 'Nunito', system-ui, sans-serif; font-weight: 600; background: var(--bg); color: var(--text); line-height: 1.6; overflow-x: clip; }
        h1, h2, h3 { margin: 0; font-family: 'Lilita One', 'Nunito', system-ui, sans-serif; font-weight: 400; line-height: 1.1; text-wrap: balance; }
        a { color: inherit; }
        a:focus-visible, summary:focus-visible { outline: 3px solid currentColor; outline-offset: 3px; border-radius: 6px; }
        .container { width: min(1100px, 100% - 2.5rem); margin: 0 auto; }

        /* Top half: the coral rival */
        .hero { position: relative; background: var(--coral); color: var(--on-coral); overflow: hidden; }
        .hero .ridge { position: absolute; left: 0; bottom: 0; width: 100%; height: 62%; }
        .hero .container { position: relative; }
        .topbar { display: flex; align-items: center; justify-content: space-between; gap: 1rem; padding: 1.25rem 0; }
        .brand { display: flex; align-items: center; gap: 0.7rem; text-decoration: none; font-family: 'Lilita One', sans-serif; font-weight: 400; font-size: 1.4rem; }
        .brand img { display: block; width: 40px; height: 40px; border-radius: 28%; }
        .topbar nav a { text-decoration: none; font-weight: 800; font-size: 0.95rem; }
        .topbar nav a:hover { text-decoration: underline; }
        .hero-grid { display: grid; grid-template-columns: 1.2fr 0.8fr; gap: 3rem; align-items: center; padding: 2rem 0 5.5rem; }
        .eyebrow { display: inline-block; padding: 0.3rem 0.9rem; border-radius: 999px; background: var(--on-coral); color: #fff; font-weight: 800; font-size: 0.85rem; margin-bottom: 1.25rem; }
        .hero h1 { font-size: clamp(2.6rem, 6vw, 4.4rem); line-height: 1.02; margin-bottom: 1.25rem; }
        .lead { font-size: 1.2rem; font-weight: 700; margin: 0 0 2rem; max-width: 33rem; }
        .cta { display: flex; align-items: center; gap: 1.25rem; flex-wrap: wrap; }
        .cta .secondary { font-weight: 800; }
        .play-button {
            display: inline-flex; align-items: center; gap: 0.75rem;
            padding: 0.7rem 1.4rem 0.7rem 1.1rem; border-radius: 18px;
            background: var(--yellow); color: var(--ink); text-decoration: none; transition: transform 0.2s;
        }
        a.play-button:hover { transform: translateY(-2px); }
        .play-button svg { width: 28px; height: 28px; flex-shrink: 0; }
        .play-button span { display: flex; flex-direction: column; line-height: 1.2; text-align: left; }
        .play-button small { font-size: 0.8rem; font-weight: 800; }
        .play-button strong { font-family: 'Lilita One', sans-serif; font-weight: 400; font-size: 1.3rem; }
        .hero-art { display: flex; justify-content: center; }
        .hero-art .device { width: min(270px, 74%); }

        /* The yellow score disc sits on the line between the two halves, as in the game */
        .disc { position: relative; z-index: 1; width: 88px; height: 88px; margin: -44px auto; border-radius: 50%; background: var(--yellow); border: 8px solid var(--ink); display: grid; place-items: center; }
        .disc svg { width: 44px; height: 44px; }

        /* Bottom half: the teal rival */
        .topics-band { background: var(--teal); color: var(--on-teal); padding: 6.5rem 0 5rem; }
        .topics-band .section-title p { color: inherit; }
        .topics { --columns: 4; display: flex; flex-wrap: wrap; justify-content: center; gap: 1rem; list-style: none; margin: 0; padding: 0; }
        .topic { width: calc((100% - (var(--columns) - 1) * 1rem) / var(--columns)); background: var(--teal-deep); border-radius: 22px; padding: 1.4rem; }
        .topic svg { display: block; width: 40px; height: 40px; color: var(--yellow); margin-bottom: 0.9rem; }
        .topic h3 { font-size: 1.35rem; margin-bottom: 0.25rem; }
        .topic p { margin: 0; line-height: 1.4; }

        section { padding: 3rem 0; }
        .topics-band + section { padding-top: 4.5rem; }
        section.hero { padding: 0; }
        .section-title { text-align: center; margin-bottom: 2.5rem; }
        .section-title h2 { font-size: clamp(1.9rem, 4vw, 2.7rem); }
        .section-title p { color: var(--muted); margin: 0.6rem 0 0; font-size: 1.05rem; }

        .screens { display: grid; grid-template-columns: repeat(4, 1fr); gap: 1.75rem; }
        .screens figure { margin: 0; text-align: center; }
        .screens figcaption { margin-top: 0.9rem; font-weight: 800; }
        .device { position: relative; display: block; padding: 8px; border-radius: 13% / 6.2%; background: var(--ink); box-shadow: 0 0 0 1px rgba(255, 255, 255, 0.12); }
        .device img { display: block; width: 100%; height: auto; border-radius: 10.5% / 5%; }

        .modes { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.25rem; }
        .mode { border-radius: 22px; padding: 1.75rem; }
        .mode:nth-child(1) { background: var(--coral); color: var(--on-coral); }
        .mode:nth-child(2) { background: var(--yellow); color: var(--ink); }
        .mode:nth-child(3) { background: var(--teal); color: var(--on-teal); }
        .mode h3 { font-size: 1.5rem; margin-bottom: 0.5rem; }
        .mode p { margin: 0; }

        .faq { max-width: 760px; margin: 0 auto; display: grid; gap: 0.75rem; }
        .faq details { background: var(--surface); border: 1px solid var(--border); border-radius: 16px; padding: 1rem 1.25rem; }
        .faq summary { cursor: pointer; font-weight: 800; }
        .faq details p { margin: 0.75rem 0 0; color: var(--muted); }
        .faq a { color: var(--accent); }

        .banner { background: var(--teal); color: var(--on-teal); border-radius: 28px; padding: 3rem 1.5rem; text-align: center; }
        .banner h2 { font-size: clamp(1.8rem, 4vw, 2.6rem); margin-bottom: 0.6rem; }
        .banner p { margin: 0 0 1.5rem; }

        footer { padding: 1.5rem 0; color: var(--muted); font-size: 0.9rem; }
        footer .container { display: flex; justify-content: space-between; gap: 1rem; flex-wrap: wrap; }
        footer a, .languages a { text-decoration: none; font-weight: 800; }
        footer a:hover, .languages a:hover, .languages a[aria-current] { color: var(--accent); }
        footer .links { display: flex; gap: 1.25rem; flex-wrap: wrap; }
        .languages { display: flex; justify-content: center; gap: 1rem; margin: 1rem 0; font-size: 0.9rem; color: var(--muted); }
        .legal { text-align: center; color: var(--muted); font-size: 0.8rem; margin: 0 0 2rem; padding: 0 1rem; }

        @media (max-width: 860px) {
            .hero-grid { grid-template-columns: 1fr; text-align: center; gap: 2.5rem; padding-top: 1rem; }
            .lead { margin-left: auto; margin-right: auto; }
            .cta { justify-content: center; }
            .topics { --columns: 2; }
            .screens { grid-template-columns: repeat(2, 1fr); }
            .modes { grid-template-columns: 1fr; }
        }
        @media (max-width: 480px) {
            .topic { padding: 1.1rem; }
            .screens { gap: 1.25rem; }
            .device { padding: 6px; }
        }
        @media (prefers-reduced-motion: reduce) {
            html { scroll-behavior: auto; }
            .play-button { transition: none; }
        }
"""

def esc(s):
    return html.escape(s, quote=True)

def play_url(campaign):
    return esc(f"{PLAY}&referrer=utm_source%3Dwebsite%26utm_medium%3Dlanding%26utm_campaign%3D{campaign}")

def play_button(t, campaign):
    if PLAY_LIVE:
        return (f'<a class="play-button" href="{play_url(campaign)}" target="_blank" rel="noopener noreferrer">{PLAY_SVG}'
                f'<span><small>{t["play_small"]}</small><strong>Google Play</strong></span></a>')
    return (f'<span class="play-button">{PLAY_SVG}'
            f'<span><small>{t["soon_small"]}</small><strong>Google Play</strong></span></span>')

def page(lang, t, path, prefix):
    url = f"{SITE}{path}"
    topics = "\n".join(
        f'''                <li class="topic">
                    <svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="{ICONS[s["icon"]]}"/></svg>
                    <h3>{s["title"]}</h3>
                    <p>{s["text"]}</p>
                </li>''' for s in t["topics"])
    screens = "\n".join(
        f'''                <figure>
                    <span class="device"><img src="{prefix}img/{s["img"]}.jpg" alt="{esc(s["alt"])}" width="720" height="1541" loading="lazy"></span>
                    <figcaption>{s["caption"]}</figcaption>
                </figure>''' for s in t["screens"])
    modes = "\n".join(
        f'''                <article class="mode">
                    <h3>{s["title"]}</h3>
                    <p>{s["text"]}</p>
                </article>''' for s in t["modes"])
    faq = "\n".join(
        f'''                <details>
                    <summary>{q["q"]}</summary>
                    <p>{q["a"]}</p>
                </details>''' for q in t["faq"])
    ld = {
        "@context": "https://schema.org", "@type": "MobileApplication",
        "name": "Outsize", "alternateName": t["store_title"], "description": t["description"],
        "operatingSystem": "Android", "applicationCategory": "GameApplication",
        "url": url, "image": f"{SITE}/outsize/img/icon-512.png",
        "screenshot": [f"{SITE}/outsize/img/{s['img']}.jpg" for s in t["screens"]],
        "inLanguage": "es", "countriesSupported": "ES",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
        "author": {"@type": "Person", "name": "Jesús Manzano", "url": f"{SITE}/"},
        "privacyPolicy": f"{SITE}/outsize/privacy/",
    }
    if PLAY_LIVE:
        ld["installUrl"] = PLAY
    play_meta = '\n    <meta name="google-play-app" content="app-id=com.jesusm.outsize">' if PLAY_LIVE else ""
    footer_play = (f'\n            <a href="{play_url("footer")}" target="_blank" rel="noopener noreferrer">Google Play</a>'
                   if PLAY_LIVE else "")
    return f'''<!DOCTYPE html>
<!-- Generated by _tools/outsize-page/build.py: edit the JSON there and rebuild. -->
<html lang="{lang}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{esc(t["title"])}</title>
    <meta name="description" content="{esc(t["description"])}">
    <link rel="canonical" href="{url}">
    <meta name="theme-color" content="#ff6a45">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="Outsize">
    <meta property="og:locale" content="{t["og_locale"]}">
    <meta property="og:url" content="{url}">
    <meta property="og:title" content="{esc(t["og_title"])}">
    <meta property="og:description" content="{esc(t["description"])}">
    <meta property="og:image" content="{SITE}/outsize/img/feature-{lang}.png">
    <meta property="og:image:alt" content="{esc(t["og_image_alt"])}">
    <meta name="twitter:card" content="summary_large_image">{play_meta}
    <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=4)}
    </script>
    <link rel="alternate" hreflang="es" href="{SITE}/outsize/">
    <link rel="alternate" hreflang="en" href="{SITE}/outsize/en/">
    <link rel="alternate" hreflang="x-default" href="{SITE}/outsize/">
    <link rel="icon" type="image/png" href="{prefix}img/icon.png">
    <link rel="apple-touch-icon" href="{prefix}img/icon.png">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Lilita+One&family=Nunito:wght@600;700;800&display=swap" rel="stylesheet">
    <style>{CSS}    </style>
</head>
<body>
<main>
    <section class="hero">
        <svg class="ridge" viewBox="0 0 1200 400" preserveAspectRatio="none" aria-hidden="true"><path fill="#d9472a" d="M0 400V270L170 110L300 250L520 40L760 330L900 200L1060 60L1200 210V400Z"/></svg>
        <div class="container">
            <header class="topbar">
                <a class="brand" href="./"><img src="{prefix}img/icon.png" alt="" width="40" height="40">Outsize</a>
                <nav><a href="/">{t["by"]}</a></nav>
            </header>
            <div class="hero-grid">
                <div>
                    <span class="eyebrow">{t["eyebrow"]}</span>
                    <h1>{t["h1"]}</h1>
                    <p class="lead">{t["lead"]}</p>
                    <div class="cta">
                        {play_button(t, "hero")}
                        <a class="secondary" href="#topics">{t["see_more"]}</a>
                    </div>
                </div>
                <div class="hero-art">
                    <span class="device"><img src="{prefix}img/answer.jpg" alt="{esc(t["screens"][1]["alt"])}" width="720" height="1541"></span>
                </div>
            </div>
        </div>
    </section>
    <div class="disc" aria-hidden="true"><svg viewBox="0 0 24 24"><path fill="none" stroke="#1d1a10" stroke-width="4" d="M4 8l8 8 8-8"/></svg></div>

    <section id="topics" class="topics-band">
        <div class="container">
            <div class="section-title">
                <h2>{t["topics_title"]}</h2>
                <p>{t["topics_sub"]}</p>
            </div>
            <ul class="topics">
{topics}
            </ul>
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
            <div class="section-title"><h2>{t["modes_title"]}</h2></div>
            <div class="modes">
{modes}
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
                <p>{t["banner_text_live"] if PLAY_LIVE else t["banner_text"]}</p>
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
            <a href="/outsize/privacy/">{t["privacy"]}</a>
        </span>
    </div>
</footer>
<nav class="languages" aria-label="{t["languages"]}">
    <a href="/outsize/" hreflang="es" lang="es"{' aria-current="page"' if lang == "es" else ""}>Español</a>
    <a href="/outsize/en/" hreflang="en" lang="en"{' aria-current="page"' if lang == "en" else ""}>English</a>
</nav>
<p class="legal">{t["legal"]}</p>
</body>
</html>
'''

def main():
    for lang, out, prefix in (("es", "outsize/index.html", ""), ("en", "outsize/en/index.html", "../")):
        t = json.loads((HERE / f"{lang}.json").read_text(encoding="utf-8"))
        path = "/outsize/" if lang == "es" else "/outsize/en/"
        target = ROOT / out
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page(lang, t, path, prefix), encoding="utf-8")
        print("wrote", out)

if __name__ == "__main__":
    main()
