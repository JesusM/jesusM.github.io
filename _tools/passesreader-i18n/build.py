#!/usr/bin/env python3
"""Builds the translated Passes Reader pages from the English one.

    python3 _tools/passesreader-i18n/build.py

passesreader/index.html is the source. Each <lang>.json next to this script holds that language's
text for the strings in EN below; the page is written to passesreader/<dir>/index.html. Every page,
the English one included, gets hreflang links and a language list in the footer, both between
markers so running this again replaces them. After changing the English page, update EN and the
translations, then run this again.
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
SOURCE = ROOT / "passesreader" / "index.html"
BASE_URL = "https://jesusm.github.io/passesreader/"

# Page folder, html lang / hreflang, Google Play hl, Open Graph locale, name in the language list.
LANGUAGES = [
    ("", "en", "en", "en_US", "English"),
    ("es", "es", "es", "es_ES", "Español"),
    ("fr", "fr", "fr", "fr_FR", "Français"),
    ("pt", "pt", "pt_BR", "pt_BR", "Português"),
    ("de", "de", "de", "de_DE", "Deutsch"),
    ("it", "it", "it", "it_IT", "Italiano"),
    ("nl", "nl", "nl", "nl_NL", "Nederlands"),
    ("pl", "pl", "pl", "pl_PL", "Polski"),
    ("tr", "tr", "tr", "tr_TR", "Türkçe"),
    ("id", "id", "id", "id_ID", "Bahasa Indonesia"),
    ("ru", "ru", "ru", "ru_RU", "Русский"),
    ("hi", "hi", "hi", "hi_IN", "हिन्दी"),
    ("ja", "ja", "ja", "ja_JP", "日本語"),
    ("ko", "ko", "ko", "ko_KR", "한국어"),
    ("zh-cn", "zh-Hans", "zh_CN", "zh_CN", "简体中文"),
    ("zh-tw", "zh-Hant", "zh_TW", "zh_TW", "繁體中文"),
]

# The English text of the page, as it appears in the HTML (entities included).
EN = {
    "title": "Passes Reader · Open .pkpass Wallet passes on Android",
    "desc": "Open .pkpass files on Android. Passes Reader keeps boarding passes, event tickets, coupons and loyalty cards in one place, with reminders, a widget and live status. Free on Google Play.",
    "og_title": "Passes Reader · Your Wallet passes on Android",
    "og_desc": "Open .pkpass files on Android: boarding passes, tickets, coupons and loyalty cards in one place. Free on Google Play.",
    "ld_desc": "Open Apple Wallet passes (.pkpass) on Android: boarding passes, event tickets, coupons and loyalty cards, with reminders, a home screen widget and live status.",
    "hero_alt": "Passes Reader showing a list of passes",
    "by": "by Jesús Manzano",
    "eyebrow": "Free on Android",
    "h1a": "Your Wallet passes, ",
    "h1b": "on Android.",
    "lead": "Got a boarding pass, concert ticket or loyalty card as a <strong>.pkpass</strong> file?\n                    Passes Reader opens Apple Wallet passes on Android, keeps them all in one place\n                    and reminds you before you need them.",
    "get_on": "Get it on",
    "see": "See what it does &darr;",
    "feat_h2": "Everything your passes need",
    "feat_p": "Boarding passes, train and event tickets, coupons, store and loyalty cards.",
    "f1h": "Open .pkpass files",
    "f1p": "Open passes from your email, downloads or file manager, or share them to the app. A .pkpasses bundle adds every pass in it at once.",
    "f2h": "Scan to add",
    "f2p": "Scan a QR code to download a pass, pick the barcode out of a photo or PDF ticket, or type its number in.",
    "f3h": "Store &amp; loyalty cards",
    "f3p": "No pass for your card? Add it yourself: pick the brand, its barcode and a photo of the card.",
    "f4h": "Reminders &amp; live status",
    "f4p": "A reminder before your flight, train or event, with the barcode right in the notification, on your watch too. On the day, a live notification counts down to departure.",
    "f5h": "Widget &amp; quick tile",
    "f5p": "See your passes on the home screen, or open the next one's barcode from Quick Settings with a single tap.",
    "f6h": "Ready to scan",
    "f6p": "Tap the barcode to show it full screen, at full brightness, with the screen kept on until you're through.",
    "f7h": "Pin, sort &amp; search",
    "f7p": "Keep today's boarding pass on top, sort by date or name, and find any pass in seconds.",
    "f8h": "Archive &amp; backup",
    "f8p": "Used passes move to the archive on their own. Back everything up to a file and restore it on a new phone.",
    "f9h": "Make it yours",
    "f9p": "Light and dark themes, font choices and the pass's own colours. In English, Spanish, French, Portuguese, German, Italian, Dutch, Polish, Turkish, Russian, Indonesian, Hindi, Japanese, Korean and Chinese.",
    "screens_h2": "Built for the moment you need it",
    "screens_p": "Clean, fast and designed for Android.",
    "s1alt": "Home screen with pinned passes, search and each pass in its own colours",
    "s1cap": "All your passes",
    "s2alt": "A boarding pass open, with its route, seat and a QR code that can switch to other barcode formats",
    "s2cap": "Boarding passes",
    "s3alt": "A concert ticket with its venue, seat and barcode, plus add to calendar and share buttons",
    "s3cap": "Event tickets",
    "s4alt": "The passes list in the dark theme",
    "s4cap": "Dark theme",
    "how_h2": "How it works",
    "st1h": "Get the app",
    "st1p": "Install Passes Reader for free from Google Play.",
    "st2h": "Add your passes",
    "st2p": "Open or share a .pkpass file, scan a QR code, or add a store card yourself.",
    "st3h": "Show and go",
    "st3p": "Get a reminder, open the pass at the gate, door or till, and you're through.",
    "faq_h2": "Questions",
    "q1": "How do I open a .pkpass file on Android?",
    "a1": "Install Passes Reader, then tap the .pkpass attachment in your email or the file in your downloads, or share it to the app. The pass is added to your list and shown with its barcode, ready to scan.",
    "q2": "Can I use Apple Wallet passes without an iPhone?",
    "a2": "Yes. Airlines, train companies, ticket sellers and shops often send Wallet passes as .pkpass files. Passes Reader opens them on any Android phone, with the same barcode, colours and details as on an iPhone.",
    "q3": "What if I only have a QR code or a PDF ticket?",
    "a3": "Scan a QR code that links to a pass to download it, or pick the barcode out of a photo or PDF ticket. You can also add a store or loyalty card by typing its number.",
    "q4": "Do my passes update when a flight or gate changes?",
    "a4": "If the pass supports updates, Passes Reader fetches the new version in the background and tells you what changed, like a new gate or departure time.",
    "q5": "Does it work offline?",
    "a5": "Yes. Your passes are stored on your phone, so the barcode opens even without signal at the gate or the door.",
    "q6": "How do I move my passes to a new phone?",
    "a6": "Back up your passes to a file from Settings, copy it to the new phone and restore it there.",
    "q7": "Is it free?",
    "a7": "Yes, Passes Reader is free on Google Play and shows ads. Read the ",
    "privacy_link": "privacy policy",
    "a7_end": ".",
    "banner_h2": "Stop emailing yourself screenshots of tickets",
    "banner_p": "Keep every pass in one place, on the phone you already have.",
    "portfolio": "Portfolio",
    "privacy": "Privacy policy",
    "tm": "Apple Wallet is a trademark of Apple Inc. Google Play is a trademark of Google LLC.\n    Passes Reader is not affiliated with Apple.",
    "languages": "Languages",
}

PLAY = "https://play.google.com/store/apps/details?id=com.jesusm.passesreader"
CSS_MARK = "/* languages */"
CSS = CSS_MARK + """
        .languages { display: flex; flex-wrap: wrap; justify-content: center; gap: 0.4rem 1rem; margin: 0 0 1rem; padding: 0 1rem; font-size: 0.85rem; }
        .languages a { color: var(--muted); text-decoration: none; }
        .languages a:hover, .languages a[aria-current] { color: var(--brand-1); }
"""


def page_url(folder):
    return BASE_URL + (folder + "/" if folder else "")


def between(text, start, end, content):
    """Puts content between the markers, replacing what was there, or before </head>/</footer>."""
    block = f"{start}\n{content}\n    {end}"
    pattern = re.compile(re.escape(start) + ".*?" + re.escape(end), re.S)
    if pattern.search(text):
        return pattern.sub(lambda _: block, text)
    return None


def chrome(text, current):
    """Adds the hreflang links and the language list for the page in folder `current`."""
    links = "\n".join(
        f'    <link rel="alternate" hreflang="{lang}" href="{page_url(folder)}">'
        for folder, lang, *_ in LANGUAGES
    ) + f'\n    <link rel="alternate" hreflang="x-default" href="{page_url("")}">'
    replaced = between(text, "<!-- hreflang -->", "<!-- /hreflang -->", links)
    if replaced is None:
        replaced = text.replace("</head>", f"    <!-- hreflang -->\n{links}\n    <!-- /hreflang -->\n</head>", 1)
    text = replaced

    items = "\n".join(
        f'        <a href="{"/passesreader/" + (folder + "/" if folder else "")}" hreflang="{lang}" lang="{lang}"'
        + (' aria-current="page"' if folder == current else "") + f">{name}</a>"
        for folder, lang, _, _, name in LANGUAGES
    )
    nav = f'    <nav class="languages" aria-label="{{languages}}">\n{items}\n    </nav>'
    replaced = between(text, "<!-- languages -->", "<!-- /languages -->", nav)
    if replaced is None:
        replaced = text.replace("</footer>", f"</footer>\n    <!-- languages -->\n{nav}\n    <!-- /languages -->", 1)
    text = replaced

    if CSS_MARK not in text:
        text = text.replace("        footer {", CSS + "        footer {", 1)
    return text


def translate(text, tr, folder, lang, hl, locale):
    def swap(old, new, count_min=1):
        nonlocal text
        n = text.count(old)
        if n < count_min:
            sys.exit(f"{lang}: '{old[:60]}' not found in the English page")
        text = text.replace(old, new)

    for key, en in EN.items():
        if key in ("lead", "tm", "ld_desc", "privacy_link", "a7_end", "languages"):
            continue
        found = False
        for old, new in ((f">{en}<", f">{tr[key]}<"), (f'="{en}"', f'="{html.escape(html.unescape(tr[key]), quote=True)}"')):
            if old in text:
                text = text.replace(old, new)
                found = True
        if not found:
            sys.exit(f"{lang}: '{key}' ({en[:50]}) not found in the English page")
    swap(f">\n                    {EN['lead']}\n", f">\n                    {tr['lead']}\n")
    swap(f"\n    {EN['tm']}\n", f"\n    {tr['tm']}\n")
    swap(json.dumps(EN["ld_desc"], ensure_ascii=False), json.dumps(tr["ld_desc"], ensure_ascii=False))
    swap(f">{EN['privacy_link']}</a>{EN['a7_end']}", f">{tr['privacy_link']}</a>{tr['a7_end']}")

    url = page_url(folder)
    swap('<html lang="en">', f'<html lang="{lang}">')
    swap(f'<link rel="canonical" href="{BASE_URL}">', f'<link rel="canonical" href="{url}">')
    swap(f'<meta property="og:url" content="{BASE_URL}">', f'<meta property="og:url" content="{url}">\n    <meta property="og:locale" content="{locale}">')
    swap(f'"url": "{BASE_URL}"', f'"url": "{url}"')
    swap('"inLanguage": ["en", "es", "fr", "pt", "de", "it", "nl", "pl", "tr", "ru", "id", "hi", "ja", "ko", "zh"]', f'"inLanguage": "{lang}"')
    swap('src="img/', 'src="../img/')
    swap('href="img/', 'href="../img/')
    swap(f'href="{PLAY}&amp;referrer=', f'href="{PLAY}&amp;hl={hl}&amp;referrer=')
    swap("utm_medium%3Dlanding%26", f"utm_medium%3Dlanding-{folder}%26")
    return text


def main():
    english = SOURCE.read_text(encoding="utf-8")
    for folder, lang, hl, locale, _ in LANGUAGES:
        if not folder:
            out = chrome(english, "").replace("{languages}", EN["languages"])
            SOURCE.write_text(out, encoding="utf-8")
            continue
        tr = json.loads((HERE / f"{folder}.json").read_text(encoding="utf-8"))
        missing = set(EN) - set(tr)
        if missing:
            sys.exit(f"{folder}.json is missing {sorted(missing)}")
        out = translate(english, tr, folder, lang, hl, locale)
        out = chrome(out, folder).replace("{languages}", tr["languages"])
        target = ROOT / "passesreader" / folder / "index.html"
        target.parent.mkdir(exist_ok=True)
        target.write_text(out, encoding="utf-8")
        print("wrote", target.relative_to(ROOT))


if __name__ == "__main__":
    main()
