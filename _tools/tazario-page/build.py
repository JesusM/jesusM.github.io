#!/usr/bin/env python3
"""Builds the Tazario landing page: tazario/index.html (en) and tazario/es/index.html (es).

Edit the texts in es.json / en.json and the layout below, then run:
    python3 _tools/tazario-page/build.py
When the app is public on Google Play, set PLAY_LIVE = True and rebuild.
"""
import html, json, pathlib

PLAY_LIVE = False
ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
SITE = "https://jesusm.github.io"
PLAY = "https://play.google.com/store/apps/details?id=com.jesusm.tazario"
PRIVACY = "https://jesusm.github.io/tazario/privacy/"

ICONS = {
    "search": "M15.5 14h-.79l-.28-.27A6.471 6.471 0 0 0 16 9.5 6.5 6.5 0 1 0 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z",
    "edit": "M3 17.25V21h3.75L17.81 9.94l-3.75-3.75L3 17.25zM20.71 7.04a.996.996 0 0 0 0-1.41l-2.34-2.34a.996.996 0 0 0-1.41 0l-1.83 1.83 3.75 3.75 1.83-1.83z",
    "calendar": "M19 4h-1V2h-2v2H8V2H6v2H5c-1.11 0-1.99.9-1.99 2L3 20c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 16H5V10h14v10z",
    "chart": "M5 9.2h3V19H5V9.2zM10.6 5h2.8v14h-2.8V5zm5.6 8H19v6h-2.8v-6z",
    "share": "M18 16.08c-.76 0-1.44.3-1.96.77L8.91 12.7c.05-.23.09-.46.09-.7s-.04-.47-.09-.7l7.05-4.11c.54.5 1.25.81 2.04.81 1.66 0 3-1.34 3-3s-1.34-3-3-3-3 1.34-3 3c0 .24.04.47.09.7L8.04 9.81C7.5 9.31 6.79 9 6 9c-1.66 0-3 1.34-3 3s1.34 3 3 3c.79 0 1.5-.31 2.04-.81l7.12 4.16c-.05.21-.08.43-.08.65 0 1.61 1.31 2.92 2.92 2.92s2.92-1.31 2.92-2.92-1.31-2.92-2.92-2.92z",
    "lock": "M18 8h-1V6c0-2.76-2.24-5-5-5S7 3.24 7 6v2H6c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V10c0-1.1-.9-2-2-2zm-6 9c-1.1 0-2-.9-2-2s.9-2 2-2 2 .9 2 2-.9 2-2 2zm3.1-9H8.9V6c0-1.71 1.39-3.1 3.1-3.1 1.71 0 3.1 1.39 3.1 3.1v2z",
}

def bean(x, y, r, angle, fill, crease):
    return (f'<g transform="translate({x} {y}) rotate({angle})"><ellipse rx="{r}" ry="{r * .68:g}" fill="{fill}"/>'
            f'<path d="M{-r * .94:g} 0C{-r * .35:g} {-r * .42:g} {r * .35:g} {r * .42:g} {r * .94:g} 0" fill="none" stroke="{crease}" stroke-width="{max(2, r * .1):g}" stroke-linecap="round"/></g>')

# The app's own illustration for each part of the catalog, from CardArt in its ui/Art.kt.
ART = {
    "variety": '<path d="M20 100C60 90 110 60 160 8" fill="none" stroke="#17351f" stroke-width="5" stroke-linecap="round"/><path d="M62 82C40 52 48 26 70 8C92 34 88 62 62 82Z" fill="#7fb069"/><path d="M108 54C124 80 146 84 168 76C160 50 136 42 108 54Z" fill="#5c9450"/><circle cx="86" cy="80" r="15" fill="#d93a3f"/><circle cx="112" cy="84" r="13" fill="#b3262e"/><circle cx="98" cy="60" r="12" fill="#e8694a"/>',
    "origin": '<circle cx="126" cy="30" r="17" fill="#f2c14e"/><path d="M0 110L52 34L88 82L114 54L171 110Z" fill="#6f1219"/><path d="M52 34L70 58L54 66L40 52Z" fill="#f3d9cf"/>',
    "process": '<ellipse cx="86" cy="60" rx="52" ry="46" fill="#b3262e"/><ellipse cx="86" cy="60" rx="40" ry="35" fill="#f6d98b"/><ellipse cx="86" cy="60" rx="31" ry="26" fill="#fff6dd"/>' + bean(86, 60, 24, -18, "#8fa37a", "#50633f"),
    "roast": bean(30, 74, 24, -35, "#c68a4e", "#7e4f24") + bean(68, 56, 24, -35, "#9a5b2e", "#5a3013") + bean(106, 40, 24, -35, "#7a431f", "#4a2a1b") + bean(144, 24, 22, -35, "#1c0f09", "#7a5136"),
}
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
        /* The four parts of the catalog, as the app draws them. */
        .catalog { display: grid; grid-template-columns: 1fr 1fr; gap: 0.9rem; width: min(440px, 100%); text-align: left; }
        .part { display: flex; flex-direction: column; justify-content: space-between; gap: 1rem; border-radius: 24px; padding: 1.1rem 1.1rem 1.2rem; color: #fff; }
        .part svg { display: block; width: 100%; height: auto; }
        .part strong { display: block; font-size: 1.3rem; font-weight: 800; line-height: 1.1; }
        .part.variety { background: #2b5a38; } .part.origin { background: #a8222b; } .part.roast { background: #472717; }
        .part.process { background: #e3a92b; color: #1e1a17; }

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
    catalog = "\n".join(
        f'''                <div class="part {c["art"]}">
                    <svg viewBox="0 0 171 110" aria-hidden="true">{ART[c["art"]]}</svg>
                    <span><strong>{c["title"]}</strong>{c["text"]}</span>
                </div>''' for c in t["catalog"])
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
        "name": "Tazario", "alternateName": t["store_title"], "description": t["description"],
        "operatingSystem": "Android", "applicationCategory": "LifestyleApplication",
        "url": url, "image": f"{SITE}/tazario/img/icon-512.png",
        "inLanguage": ["en", "es"],
        "author": {"@type": "Person", "name": "Jesús Manzano", "url": f"{SITE}/"},
        "privacyPolicy": PRIVACY,
    }
    if PLAY_LIVE:
        ld["installUrl"] = PLAY
    play_meta = '\n    <meta name="google-play-app" content="app-id=com.jesusm.tazario">' if PLAY_LIVE else ""
    footer_play = (f'\n            <a href="{esc(PLAY)}&amp;referrer=utm_source%3Dwebsite%26utm_medium%3Dlanding%26utm_campaign%3Dfooter" target="_blank" rel="noopener noreferrer">Google Play</a>'
                   if PLAY_LIVE else "")
    return f'''<!DOCTYPE html>
<!-- Generated by _tools/tazario-page/build.py: edit the JSON there and rebuild. -->
<html lang="{lang}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{esc(t["title"])}</title>
    <meta name="description" content="{esc(t["description"])}">
    <link rel="canonical" href="{url}">
    <meta name="theme-color" content="#a8222b">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="Tazario">
    <meta property="og:locale" content="{t["og_locale"]}">
    <meta property="og:url" content="{url}">
    <meta property="og:title" content="{esc(t["og_title"])}">
    <meta property="og:description" content="{esc(t["description"])}">
    <meta property="og:image" content="{SITE}/tazario/img/share.jpg">
    <meta property="og:image:width" content="1024">
    <meta property="og:image:height" content="500">
    <meta property="og:image:alt" content="{esc(t["store_title"])}">
    <meta name="twitter:card" content="summary_large_image">{play_meta}
    <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=4)}
    </script>
    <link rel="alternate" hreflang="en" href="{SITE}/tazario/">
    <link rel="alternate" hreflang="es" href="{SITE}/tazario/es/">
    <link rel="alternate" hreflang="x-default" href="{SITE}/tazario/">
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
            Tazario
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
                <div class="catalog">
{catalog}
                </div>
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
    <a href="/tazario/" hreflang="en" lang="en"{' aria-current="page"' if lang == "en" else ""}>English</a>
    <a href="/tazario/es/" hreflang="es" lang="es"{' aria-current="page"' if lang == "es" else ""}>Español</a>
</nav>
<p class="legal">{t["legal"]}</p>
</body>
</html>
'''

def main():
    for lang, out, prefix in (("en", "tazario/index.html", ""), ("es", "tazario/es/index.html", "../")):
        t = json.loads((HERE / f"{lang}.json").read_text(encoding="utf-8"))
        path = "/tazario/" if lang == "en" else "/tazario/es/"
        target = ROOT / out
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page(lang, t, path, None, None, None, prefix), encoding="utf-8")
        print("wrote", out)

if __name__ == "__main__":
    main()
