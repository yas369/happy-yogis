#!/usr/bin/env python3
"""Shared shell for the Happy Yogis site: head, nav, footer, CSS, JS.

Design decisions taken deliberately, after checking against the generic
AI-design tells the brief lists:
  - no tracked-out all-caps eyebrow labels (the old .kicker is gone)
  - no shadows anywhere; surfaces separate by 1px rules and ground colour
  - no arrows appended to buttons; only on links that leave the site
  - no numbered markers
Motion: one page-load moment (the next-class panel resolving). Everything
else responds to a real user action.
"""
import os
import html as _html
import json
from urllib.parse import quote

# The site root, derived from this file's location so a clone works
# wherever it sits. HAPPY_YOGIS_ROOT overrides it if ever needed.
OUT = os.environ.get("HAPPY_YOGIS_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://happyyogis.in"
WA = "https://wa.me/919994247450"
PHONE_HREF = "tel:+919994247450"
PHONE_TEXT = "+91 99942 47450"
MAPS = ("https://www.google.com/maps/search/?api=1"
        "&query=SSM+Nagar+New+Perungalathur+Chennai")

# One family: DM Sans carries every heading, the wordmark, body copy and UI.
# Headings are set at 500 - enough to hold the hierarchy without shouting, with
# the scale still doing most of the work.
#
# Self-hosted rather than pulled from Google. Fetching it from there costs two
# DNS lookups and two TLS handshakes in series - the stylesheet has to arrive
# before the browser even learns the font URL - and if either host is
# unreachable every heading silently falls back. On the origin it is one
# already-connected request, preloaded alongside the HTML.
#
# DM Sans v17 is a variable font, so one file serves 400-600 through the weight
# axis; that is why a single src covers every weight the site uses. The
# unicode-range split is Google's own: only the latin file is fetched today, and
# latin-ext waits unused until a page needs something like a rupee sign.
FONT_FACE = """
        @font-face {
            font-family: 'DM Sans';
            font-style: normal;
            font-weight: 400 600;
            font-display: swap;
            src: url(/dm-sans-latin.woff2) format('woff2');
            unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6,
                U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC,
                U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD;
        }
        @font-face {
            font-family: 'DM Sans';
            font-style: normal;
            font-weight: 400 600;
            font-display: swap;
            src: url(/dm-sans-latin-ext.woff2) format('woff2');
            unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7,
                U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F,
                U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C0, U+2113,
                U+2C60-2C7F, U+A720-A7FF;
        }
        /* Cormorant Garamond carries the display type - headings, the wordmark
           and the italic labels. It is subset to ASCII plus the typographic
           punctuation the site actually sets, which took the pair from 77 KB
           to 36 KB; it never sets body copy, so it needs nothing more. Same
           posture as DM Sans: self-hosted, preloaded, no third-party request
           and no stylesheet standing between the browser and the font. */
        @font-face {
            font-family: 'Cormorant Garamond';
            font-style: normal;
            font-weight: 300 600;
            font-display: swap;
            src: url(/cormorant.woff2) format('woff2');
            unicode-range: U+0020-007E, U+00A0, U+00B7, U+2013-2014,
                U+2018-2019, U+201C-201D, U+2026, U+20B9;
        }
        @font-face {
            font-family: 'Cormorant Garamond';
            font-style: italic;
            font-weight: 300 500;
            font-display: swap;
            src: url(/cormorant-italic.woff2) format('woff2');
            unicode-range: U+0020-007E, U+00A0, U+00B7, U+2013-2014,
                U+2018-2019, U+201C-201D, U+2026, U+20B9;
        }
"""


def wa(msg):
    return f"{WA}?text={quote(msg)}"


def icon(name, cls="w-5 h-5"):
    return (f'<svg class="i {cls}" aria-hidden="true" focusable="false">'
            f'<use href="#i-{name}"></use></svg>')


# The compiled Tailwind stylesheet, inlined rather than linked so the page
# needs no blocking request at all. Built by buildall.py, which generates the
# markup once without it, runs the Tailwind CLI over that markup, then
# regenerates with the result in hand - compiling from CSS-free HTML so the
# extractor never reads its own output back as class names.
# Noto Sans Tamil, declared for the Tamil block only. DM Sans has no Tamil
# glyphs at all - its subsets stop at latin-ext - so without this every Tamil
# page would fall back to whatever face the device happens to carry. Scoping
# the unicode-range to Tamil means Latin text still renders in DM Sans, and an
# English page never downloads this file.
TAMIL_FACE = """
        @font-face {
            font-family: 'Noto Sans Tamil';
            font-style: normal;
            /* The shipped file is variable across 100-900, so opening the
               descriptor up costs nothing and lets Tamil headings sit at 300
               to answer the light serif on the English pages. Noto Serif Tamil
               would have been the closer match but costs 53 KB, which the
               page budget would not carry. */
            font-weight: 300 600;
            /* swap reflowed the whole Tamil hero when this arrived, which was
               almost all of the page's 0.099 CLS. optional lets the browser
               skip the swap on a load where the font is late rather than
               shift the page under the reader - and every device that reads
               Tamil ships a Tamil system font, so the fallback is never tofu.
               It is preloaded and cached, so most loads still get it. */
            font-display: optional;
            src: url(/noto-tamil.woff2) format('woff2');
            unicode-range: U+0964-0965, U+0B82-0BFA, U+200C-200D, U+20B9, U+25CC;
        }
        :lang(ta) body {
            font-family: 'Noto Sans Tamil', 'DM Sans', system-ui, sans-serif;
        }
        /* Tamil has no Cormorant, so its display type is the same Noto face
           set light and large - the weight and scale carry the character that
           the serif carries in English. */
        :lang(ta) h1, :lang(ta) h2, :lang(ta) h3, :lang(ta) .display {
            font-family: 'Noto Sans Tamil', 'Cormorant Garamond', serif;
            font-weight: 300;
        }
        /* Tamil words are long and do not hyphenate. "பெருங்களத்தூர்" alone
           measures 387px at the Latin d1 size, which is wider than a 390px
           phone - and since a grid item will not shrink below its longest
           word, that one word pushed the whole hero off the screen. The scale
           steps down until it fits, break-word catches anything longer in
           future, and the line box opens up because Tamil carries taller
           ascenders and descenders than Latin. */
        :lang(ta) h1 { font-size: clamp(2.05rem, 5.2vw, 3.5rem); line-height: 1.18; }
        /* Tamil sets wider than Latin at the same point size, so its display
           steps come down too. Left at the Latin sizes, single compounds ran
           past their columns at desktop widths - peruNGkaLattUril measured
           473px in a 416px column - and the page scrolled sideways. */
        :lang(ta) h2 { line-height: 1.22; font-size: clamp(1.5rem, 2.8vw, 2.35rem); }
        :lang(ta) h3 { font-size: clamp(1.12rem, 1.5vw, 1.4rem); }
        :lang(ta) h1, :lang(ta) h2, :lang(ta) h3, :lang(ta) .display,
        :lang(ta) p, :lang(ta) li, :lang(ta) address, :lang(ta) figcaption,
        :lang(ta) dt, :lang(ta) dd, :lang(ta) blockquote, :lang(ta) summary {
            overflow-wrap: break-word;
        }
        /* Tamil words run long, and a grid track sized `auto` cannot fall
           below the widest unbreakable word in it - so on a 320px phone one
           word like "peruNGkaLattUr" was widening the hero track past the
           screen no matter how freely the text was allowed to wrap.
           overflow-wrap alone does not help: it breaks the rendered line but
           leaves the min-content width computed from the whole word. Clearing
           the automatic minimum size lets the track shrink; the rule above
           then breaks the word to fit. */
        :lang(ta) .grid > * { min-width: 0; }
        /* Tamil compounds run to nineteen characters, and on a 320-360px
           phone the longest of them - peruNGkaLattUril, tAmparattilirundhu -
           are wider than the column at the Latin heading sizes. Breaking them
           works but splits a word mid-cluster, so the headings step down just
           on those widths and the words stay whole. Above 384px the Latin
           sizes already fit and nothing changes. */
        @media (max-width: 24rem) {
            :lang(ta) h1 { font-size: clamp(1.6rem, 8.4vw, 2.05rem); }
            :lang(ta) h2 { font-size: clamp(1.5rem, 7.7vw, 1.875rem); }
        }
"""

TAILWIND = ""
_tw = os.environ.get("TW_CSS")
if _tw and os.path.exists(_tw):
    TAILWIND = "\n" + open(_tw, encoding="utf-8").read().strip() + "\n"

CSS = FONT_FACE + TAILWIND + """
        /* These mirror the Tailwind tokens exactly. They are consumed by the
           hand-written components below - carousel, FAQ, mobile menu, lightbox
           - which would otherwise keep rendering the palette the site used
           before, while everything class-driven moved on without them. */
        :root {
            --ink:#10263A; --blue:#1F4E79; --sky:#4DA8DA;
            /* Mirrors tw.config.js. `line` stays at D3E0EA while the two
               grounds lighten - see the note there. */
            --sand:#E4EDF6; --paper:#FAFCFE; --line:#D3E0EA; --muted:#5A6B7B;
            --clay:#755C36;
            /* Mock-up: one saffron accent, for the main booking buttons only.
               Ink text on it is 5.4:1; white on it would fail, so never use it. */
            --saffron:#FF6A00; --saffron-hi:#FF8A2B;
        }
        html { scroll-behavior: smooth; }
        body { -webkit-font-smoothing: antialiased; }
        /* The nav is fixed, so an anchor jump would otherwise land the target
           heading underneath it. Only applies when the element is scrolled to. */
        [id] { scroll-margin-top: 5rem; }

        h1, h2, h3, .display {
            font-family: 'DM Sans', system-ui, -apple-system, 'Segoe UI', sans-serif;
            font-weight: 500;
        }
        .lede { font-size: clamp(1.0625rem, 1.35vw, 1.1875rem); line-height: 1.65; }

        /* ---- scroll reveals: opacity and transform only, once per element,
           and gated on .js so nothing is ever hidden without a script ---- */
        .js .reveal { opacity:0; transform:translateY(14px); }
        .js .reveal.is-in {
            opacity:1; transform:none;
            transition:opacity .7s cubic-bezier(.2,.7,.3,1) var(--d, 0ms),
                       transform .7s cubic-bezier(.2,.7,.3,1) var(--d, 0ms);
        }

        /* ---- bento: a 1px grid gap over the rule colour draws the dividers,
           so the tiles separate without a single shadow ---- */
        .bento { display:grid; gap:1px; background:var(--line);
                 border:1px solid var(--line); border-radius:.25rem; overflow:hidden; }
        /* The health bento ends in a photograph, which cannot sit inside the
           <dl>: a div child of a definition list has to wrap a dt/dd pair. It
           lives directly below instead, and these two join the seam so the
           whole thing still reads as one panel. The foot keeps its top border,
           which supplies the hairline the grid gap used to draw. */
        .bento-open-b { border-bottom:0; border-bottom-left-radius:0; border-bottom-right-radius:0; }
        /* Language toggle. Only rendered where the page actually has a
           counterpart, so it can never point at a page that does not exist.
           The Tamil label falls back to a system Tamil face on English pages -
           shipping the 50K webfont everywhere for one word is not worth it,
           and every platform we care about has one. */
        .lang-toggle { display:inline-flex; align-items:center; border:1px solid var(--line);
                       border-radius:999px; overflow:hidden; background:var(--paper); }
        .lang-toggle > * { padding:.3rem .6rem; font-size:12.5px; line-height:1.4;
                           color:var(--muted); text-decoration:none; }
        .lang-toggle > a:hover { color:var(--ink); background:var(--sand); }
        .lang-toggle [aria-current] { background:var(--ink); color:#fff; font-weight:500; }
        .lang-ta { font-family:'Noto Sans Tamil','Nirmala UI','Latha',sans-serif; }

        .bento-foot { border:1px solid var(--line); overflow:hidden;
                      border-bottom-left-radius:.25rem; border-bottom-right-radius:.25rem; }

        svg.i { fill: none; stroke: currentColor; stroke-width: 1.75;
                stroke-linecap: round; stroke-linejoin: round; }

        .sr-only { position:absolute; width:1px; height:1px; padding:0; margin:-1px;
                   overflow:hidden; clip:rect(0,0,0,0); white-space:nowrap; border:0; }
        .skip-link { position:absolute; left:50%; top:0; transform:translate(-50%,-120%);
                     z-index:100; background:var(--blue); color:#fff; padding:.75rem 1.5rem;
                     border-radius:0 0 .375rem .375rem; font-weight:600; transition:transform .2s ease; }
        .skip-link:focus { transform:translate(-50%,0); }

        /* ---- analytics choice: slides up until the visitor picks ----
           Below the nav (50) and mobile menu (60), above the WhatsApp
           button (40), which site-interactions.js lifts clear of it while
           it is open. Transform only, so it never shifts the layout. */
        .consent { position:fixed; left:0; right:0; bottom:0; z-index:45;
                   background:var(--paper); border-top:1px solid var(--line);
                   box-shadow:0 -4px 16px rgba(16,38,58,.08);
                   padding-bottom:env(safe-area-inset-bottom);
                   transform:translateY(100%); transition:transform .28s cubic-bezier(.4,0,1,1); }
        .consent.is-open { transform:none; transition:transform .55s cubic-bezier(.3,1.35,.5,1); }
        .consent::after { content:''; position:absolute; left:0; right:0; top:100%; height:24px; background:var(--paper); }

        /* ---- Mock-up: light glass and a saffron accent ----
           Glass sits on three things only: the nav, this bar and the text
           panel over the class photo. Each blurs a small strip, the radius
           stays at 12-14px, and a browser without backdrop-filter (or a
           visitor who asks for less transparency) gets the solid colour. */
        .glass-bar { background:rgba(250,252,254,.97); }
        .consent { border-top-color:rgba(211,224,234,.9); }
        .glass-panel { background:rgba(6,20,34,.80); border:1px solid rgba(255,255,255,.14);
            border-radius:1rem; padding:1.5rem 1.35rem 1.65rem;
            box-shadow:0 18px 40px -18px rgba(0,0,0,.55); }
        @media (min-width:640px) { .glass-panel { padding:2rem 2.1rem 2.2rem; } }
        @supports ((-webkit-backdrop-filter:blur(1px)) or (backdrop-filter:blur(1px))) {
            .glass-bar { background:rgba(250,252,254,.72);
                -webkit-backdrop-filter:blur(12px) saturate(160%); backdrop-filter:blur(12px) saturate(160%); }
            .consent { background:rgba(250,252,254,.78);
                -webkit-backdrop-filter:blur(14px) saturate(160%); backdrop-filter:blur(14px) saturate(160%); }
            .glass-panel { background:rgba(6,20,34,.46);
                -webkit-backdrop-filter:blur(10px) saturate(140%); backdrop-filter:blur(10px) saturate(140%); }
        }
        @media (prefers-reduced-transparency: reduce) {
            .glass-bar, .consent { background:var(--paper); -webkit-backdrop-filter:none; backdrop-filter:none; }
            .glass-panel { background:rgba(6,20,34,.86); -webkit-backdrop-filter:none; backdrop-filter:none; }
        }
        .btn-saffron { background:var(--saffron) !important; color:var(--ink) !important; font-weight:600;
            box-shadow:0 0 0 1px rgba(255,106,0,.55), 0 0 16px rgba(255,106,0,.55), 0 0 40px -6px rgba(255,106,0,.6);
            transition:background-color .15s ease, box-shadow .2s ease, transform .15s ease; }
        .btn-saffron:hover { background:var(--saffron-hi) !important; color:var(--ink) !important;
            box-shadow:0 0 0 1px rgba(255,138,43,.7), 0 0 22px rgba(255,106,0,.75), 0 0 56px -4px rgba(255,106,0,.8); }
        .btn-saffron:active { transform:translateY(1px); }
        .btn-saffron:focus-visible { outline:2px solid var(--paper); outline-offset:3px;
            box-shadow:0 0 0 5px var(--ink); }
        .quick-contact a { transition:background-color .15s ease, transform .35s ease; }
        .consent-open .quick-contact a { transform:translateY(calc(-1 * var(--consent-h, 0px))); }
        @media (prefers-reduced-motion: reduce) {
            .consent, .quick-contact a, .btn-saffron { transition:none; }
        }
        /* ---- Preview: neon saffron on every button and link ----
           Buttons get a neon fill or a neon outline with ink text (5.4:1).
           Links on light sections use a deep saffron (5.1:1 on sand, 5.9:1
           on paper) under a neon underline, because neon text on white is
           only about 2.5:1. Links on dark sections are full neon (6.6:1). */
        :root { --saffron-deep:#A84300; }

        /* Solid buttons that used to be ink or green */
        a.bg-ink.rounded, a[data-trial-link], a[target="_blank"].bg-ink {
            background:var(--saffron) !important; color:var(--ink) !important; font-weight:600;
            box-shadow:0 0 0 1px rgba(255,106,0,.55), 0 0 14px rgba(255,106,0,.5);
            transition:background-color .15s ease, box-shadow .2s ease; }
        a.bg-ink.rounded:hover, a[data-trial-link]:hover, a[target="_blank"].bg-ink:hover {
            background:var(--saffron-hi) !important; color:var(--ink) !important;
            box-shadow:0 0 0 1px rgba(255,138,43,.7), 0 0 22px rgba(255,106,0,.7); }

        /* Outline buttons, see-more pills, filters and arrows */
        a.border.font-medium, button.border.font-medium, button.filter, button.rev-btn {
            border:1.5px solid var(--saffron) !important; color:var(--ink) !important;
            background-color:rgba(255,106,0,.08) !important;
            box-shadow:0 0 12px -2px rgba(255,106,0,.45);
            transition:background-color .15s ease, box-shadow .2s ease, color .15s ease; }
        a.border.font-medium:hover, button.border.font-medium:hover,
        button.filter:hover, button.rev-btn:not(:disabled):hover {
            background-color:var(--saffron) !important; color:var(--ink) !important;
            box-shadow:0 0 0 1px rgba(255,138,43,.7), 0 0 20px rgba(255,106,0,.65); }
        button.filter[aria-pressed="true"] {
            background-color:var(--saffron) !important; color:var(--ink) !important;
            border-color:var(--saffron) !important; font-weight:600;
            box-shadow:0 0 0 1px rgba(255,106,0,.55), 0 0 16px rgba(255,106,0,.55); }

        /* Text links on light sections */
        main a.text-blue, main a.underline, main a[class*="hover:text-blue"],
        .consent a, .guide-link {
            color:var(--saffron-deep) !important;
            text-decoration-line:underline; text-decoration-color:var(--saffron);
            text-decoration-thickness:2px; text-underline-offset:3px; }
        .guide-link { text-decoration-line:none; }
        main a.text-blue:hover, main a.underline:hover, main a[class*="hover:text-blue"]:hover,
        .consent a:hover, .guide-link:hover {
            color:#8A3700 !important; text-decoration-color:var(--saffron-hi);
            text-decoration-thickness:3px; }
        .guide-link svg, .guide-link:hover svg { color:var(--saffron-deep) !important; }
        main a.border.font-medium { text-decoration-line:none; }

        /* Menu links: dark text at rest so the trial button stays the
           brightest thing in the bar, deep saffron and a neon line on hover */
        .nav-link { position:relative; }
        .nav-link::after { content:''; position:absolute; left:0; right:0; bottom:-6px; height:2px;
            background:var(--saffron); box-shadow:0 0 8px rgba(255,106,0,.7);
            transform:scaleX(0); transform-origin:left; transition:transform .2s ease; }
        .nav-link:hover, .nav-link[aria-current] { color:var(--saffron-deep) !important; }
        .nav-link:hover::after, .nav-link[aria-current]::after { transform:scaleX(1); }
        .mobile-link.block:hover { color:var(--saffron-deep) !important; }
        header a[class*="hover:text-blue"]:hover { color:var(--saffron-deep) !important; }

        /* Links and outline buttons on dark sections: full neon */
        footer a, .studio-hero a.studio-hero__secondary, .glass-panel a:not(.btn-saffron) {
            color:var(--saffron-hi) !important; transition:color .15s ease, text-shadow .2s ease; }
        footer a:hover, .studio-hero a.studio-hero__secondary:hover,
        .glass-panel a:not(.btn-saffron):hover {
            color:#FFB066 !important; text-shadow:0 0 12px rgba(255,106,0,.65); }
        .studio-hero a.studio-hero__secondary {
            text-decoration-line:underline; text-decoration-color:var(--saffron);
            text-decoration-thickness:2px; text-underline-offset:4px; }
        a[class*="border-white"] {
            border:1.5px solid var(--saffron) !important; color:var(--paper) !important;
            box-shadow:0 0 14px -2px rgba(255,106,0,.55); text-shadow:none !important; }
        a[class*="border-white"]:hover {
            background:var(--saffron) !important; color:var(--ink) !important; }

        /* Timetable rows and FAQ */
        /* Doubled class: the timetable's own rules come later in this file. */
        .slot.slot:hover { background:rgba(255,106,0,.06); }
        .slot.slot[data-next] { background:rgba(255,106,0,.07); box-shadow:inset 3px 0 0 var(--saffron); }
        .slot.slot[data-next] .slot__t { color:var(--saffron-deep); }
        .faq-q svg { color:var(--saffron-deep); }
        .faq-q:hover span { color:var(--saffron-deep); }

        @media (prefers-reduced-motion: reduce) {
            .nav-link::after, a.border.font-medium, button.filter, button.rev-btn,
            footer a, a[data-trial-link], a.bg-ink.rounded { transition:none; }
        }

        a:focus-visible, button:focus-visible, input:focus-visible,
        select:focus-visible, textarea:focus-visible {
            outline:2px solid var(--blue); outline-offset:2px; border-radius:2px;
        }

        .nav-scrolled { border-bottom-color: var(--line); }

        /* ---- mobile menu ---- */
        .mobile-menu { position:fixed; inset:0; z-index:60; visibility:hidden; }
        .mobile-menu::before { content:''; position:absolute; inset:0;
            background:rgba(17,24,32,0); transition:background .3s ease; }
        .mobile-menu.open { visibility:visible; }
        .mobile-menu.open::before { background:rgba(17,24,32,.45); }
        .mobile-menu-panel { position:absolute; top:0; right:0; bottom:0; width:100%;
            max-width:21rem; background:#fff; transform:translateX(100%);
            transition:transform .28s cubic-bezier(.4,0,1,1); display:flex; flex-direction:column;
            box-shadow:24px 0 0 #fff; }
        .mobile-menu.open .mobile-menu-panel { transform:translateX(0); transition:transform .5s cubic-bezier(.3,1.25,.5,1); }

        /* ---- the one page-load moment: the next-class panel resolving ---- */
        @keyframes settle { from { opacity:0; transform:translateY(6px); } to { opacity:1; transform:none; } }
        .settle { animation: settle .5s cubic-bezier(.2,.7,.3,1) both; }

        /* ---- batch list (hero) ---- */
        .batch { display:block; width:100%; text-align:left; border-top:1px solid var(--line);
                 padding:.9rem 0; transition:padding-left .2s ease; }
        .batch:hover { padding-left:.35rem; }
        .batch[aria-expanded="true"] { padding-left:.35rem; }
        .batch-detail { overflow:hidden; }
        .batch-now { color:var(--blue); font-weight:600; }

        /* ---- hero fact line: flows and wraps, no boxes ----
           No separator glyph between items: the line wraps at every width the
           hero column takes, and a ::before dot orphans at the start of each
           wrapped line. Spacing carries the separation instead. */
        .factline { display:flex; flex-wrap:wrap; column-gap:2rem; row-gap:.55rem; }

        /* ---- class filter ---- */
        .filter[aria-pressed="true"] { background:var(--ink); color:#fff; border-color:var(--ink); }
        .class-item[hidden] { display:none; }

        /* ---- reviews carousel ----
           A scroll-snap track, so it swipes natively on touch and scrolls with
           the arrow keys when focused; the controls below it are added by CSS
           only once the script has wired them up (.is-ready), so nothing dead
           is shown if the script never runs. */
        .rev-track { display:flex; align-items:stretch; overflow-x:auto; overflow-y:hidden;
                     scroll-snap-type:x mandatory; scroll-behavior:smooth;
                     scrollbar-width:none; -webkit-overflow-scrolling:touch;
                     transition:height .3s ease; }
        /* The script sets the track's height to the cards actually in view, so
           one long quote does not leave a dead band under every short one; this
           class lets it measure their natural heights first. */
        .rev-track::-webkit-scrollbar { display:none; }
        .rev-slide { flex:0 0 100%; scroll-snap-align:start; }
        @media (min-width:768px) { .rev-slide { flex-basis:50%; } }
        .rev-controls { display:none; flex-wrap:wrap; row-gap:.75rem; }
        .rev.is-ready .rev-controls { display:flex; }
        .rev-btn { display:inline-flex; align-items:center; justify-content:center;
                   width:2.25rem; height:2.25rem; border:1px solid var(--line);
                   border-radius:9999px; background:var(--paper); color:var(--ink);
                   transition:border-color .2s ease, background .2s ease; }
        .rev-btn:hover { border-color:var(--ink); background:#fff; }

        /* A review is quoted whole, never cut off mid-sentence. The track's
           script already sizes it to the cards in view, so a long quote no
           longer needs clamping to keep the row level. */
        .rev-q { font-size:18px; line-height:1.6; }
        @media (max-width:40rem) { .rev-q { font-size:17px; } }

        /* Keeps the standfirsts in the journal grid to two lines, so the rows
           line up whatever length each post's opening sentence is. */
        .clamp-2 { display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical;
                   overflow:hidden; }
        /* Two lines keeps the review cards level with each other across a row.
           A phone shows one card at a time, so there is no row to level and
           two lines of a narrow column cut the quote off after a few words. */
        @media (max-width: 40rem) { .clamp-2 { -webkit-line-clamp:5; } }

        /* ---- FAQ: the plus turns into a cross while its answer is open.
           .is-open was being toggled with nothing listening to it. ---- */
        .faq-q svg { transition:transform .3s cubic-bezier(.4,0,.2,1); }
        .faq-item.is-open .faq-q svg { transform:rotate(45deg); }

        .lightbox { display:none; position:fixed; inset:0; background:rgba(12,16,20,.94);
                    z-index:100; align-items:center; justify-content:center; padding:1.5rem; }
        .lightbox.active { display:flex; }
        .gallery-controls { position:absolute; inset:auto 1rem 1rem; display:flex; align-items:center; justify-content:center; gap:1rem; color:white; }
        .gallery-controls button { min-width:44px; min-height:44px; background:#16202b; border:1px solid #d3e0ea; border-radius:6px; }
        .gallery-controls p { max-width:32rem; margin:0; text-align:center; }
        .gallery-controls button:disabled { opacity:.45; }
        .lightbox img { max-height:72vh; }
        .rev-btn:disabled { opacity:.45; cursor:default; }
        [data-enhanced][hidden], [data-gallery-group][hidden], [data-schedule-centre][hidden] { display:none !important; }
        main [id], #analytics-settings { scroll-margin-top:6rem; }
        :focus-visible { outline:2px solid #155c8b; outline-offset:3px; }
        .lightbox :focus-visible { outline-color:white; }


        /* ============================================================
           Warm redesign. Everything below rides on the retuned Tailwind
           tokens, so it reaches every page at once rather than being
           re-specified per template.
           ============================================================ */

        /* Decorative tints. These never carry text - the text-safe members
           of the palette are the Tailwind tokens sky/clay/muted, each of
           which clears 4.5:1 on the lightest ground it sits on. */
        :root {
            --sage-soft:#D5E7F2; --amber-soft:#B08D57; --clay-soft:#4DA8DA;
            --card:#FFFFFF;
            /* Proportional, so the dome keeps its shape whatever the frame:
               a fixed radius turned wide boxes into near-semicircles and cut
               the tops off raised arms. */
            --arch:50% 50% .9rem .9rem / 30% 30% .9rem .9rem;
            --ease:cubic-bezier(.22,.7,.3,1);
        }

        /* Display type is the serif; body copy stays DM Sans. Cormorant sets
           light and small, so it wants a lower weight and more room. */
        h1, h2, h3, .display {
            font-family:'Cormorant Garamond', Georgia, 'Times New Roman', serif;
            font-weight:400; letter-spacing:0;
            /* Cormorant defaults to oldstyle figures, which sat oddly beside
               the sans lining figures in the same schedule row. */
            font-variant-numeric:lining-nums;
        }
        /* 300 is the bottom of the variable range. At 7rem it is the whole
           point of the headline: large and light rather than large and loud. */
        h1, .text-d1 { font-weight:300; }

        /* An italic serif label instead of a tracked-out uppercase one. */
        .lbl {
            font-family:'Cormorant Garamond', Georgia, serif; font-style:italic;
            font-size:1.2rem; line-height:1.4; color:var(--clay); margin:0;
        }
        :lang(ta) .lbl { font-family:'Noto Sans Tamil', serif; font-style:normal;
                         font-size:1.05rem; }
        /* A heading used as a control label is interface, not display type.
           Cormorant at 15.5px is too delicate to tap confidently, so the FAQ
           questions keep the body face even though they are h3 for structure. */
        .faq-q, .faq-q span { font-family:'DM Sans', system-ui, sans-serif; }

        /* Softer geometry throughout: cards and photographs get a real
           radius, and anything that reads as a button becomes a pill. */
        .rounded { border-radius:.85rem; }
        [class~="bg-ink"][class~="rounded"],
        [class~="bg-blue"][class~="rounded"],
        [class~="bg-amber"][class~="rounded"] { border-radius:999px; }

        /* The arch: a doorway shape, used for every portrait-format photo. */
        .arch { border-radius:var(--arch); overflow:hidden; }
        .arch img, img.arch { width:100%; height:100%; object-fit:cover; display:block; }

        /* ---- transitions -------------------------------------------------
           1. between pages, 2. on scroll, 3. on hover/press, 4. on load.
           All four are transform/opacity only, so none of them can move
           the layout or cost a reflow. */

        /* 1. Page to page. Same-origin navigations cross-fade instead of
              blinking white. Costs nothing and is ignored where unsupported. */
        @view-transition { navigation: auto; }
        ::view-transition-old(root) { animation:vt-out .3s var(--ease) both; }
        ::view-transition-new(root) { animation:vt-in .42s var(--ease) both; }
        /* The outgoing page slides off to the left as the new one comes in
           from the right - the gesture of turning a page rather than a
           cross-fade. Transform and opacity only, so neither frame costs a
           layout. The distance is small: 3vw reads as movement without the
           page appearing to fly. */
        @keyframes vt-out { to { opacity:0; transform:translate3d(-3vw,0,0); } }
        @keyframes vt-in  { from { opacity:0; transform:translate3d(3vw,0,0); } }

        /* ---- Motion pass: splash, springy popups, reveals, press ---- */
        .splash { display:none; }
        .splash-on .splash { position:fixed; inset:0; z-index:200; display:flex;
            flex-direction:column; align-items:center; justify-content:center; gap:1.6rem;
            background:#fff; animation:splash-away .3s 1.6s ease forwards; }
        .splash-done .splash { opacity:0; scale:1.04; pointer-events:none;
            transition:opacity .3s ease, scale .3s ease; }
        .splash__mark { position:relative; width:132px; height:132px; }
        .splash__ring { position:absolute; inset:0; rotate:-90deg; overflow:visible; }
        .splash__ring circle { fill:none; stroke:var(--saffron); stroke-width:3; stroke-linecap:round;
            stroke-dasharray:390; stroke-dashoffset:390;
            filter:drop-shadow(0 0 6px rgba(255,106,0,.55));
            animation:ring-draw .65s .05s cubic-bezier(.6,0,.3,1) forwards; }
        .splash__logo { position:absolute; inset:16px; border-radius:50%;
            background:#fff url(/splash-logo.webp) center/contain no-repeat;
            opacity:0; scale:.6;
            animation:logo-pop .55s .12s cubic-bezier(.3,1.6,.5,1) forwards,
                      logo-breathe 1.6s .7s ease-in-out infinite alternate; }
        .splash__leaf { position:absolute; left:50%; top:50%; width:11px; height:11px; margin:-5.5px;
            border-radius:0 60% 0 60%; background:var(--saffron);
            box-shadow:0 0 8px rgba(255,106,0,.6);
            transform:rotate(var(--a)) translateY(-74px) scale(0);
            animation:leaf-pop .4s var(--t) cubic-bezier(.3,1.8,.5,1) forwards; }
        .splash__dots { display:flex; gap:.55rem; }
        .splash__dots i { width:9px; height:9px; border-radius:50%; background:var(--saffron);
            animation:dot-hop .9s ease-in-out infinite; }
        .splash__dots i:nth-child(2) { background:var(--blue); animation-delay:.12s; }
        .splash__dots i:nth-child(3) { background:var(--saffron-hi); animation-delay:.24s; }
        @keyframes ring-draw { to { stroke-dashoffset:0; } }
        @keyframes logo-pop { to { opacity:1; scale:1; } }
        @keyframes logo-breathe { from { transform:scale(1); } to { transform:scale(1.05); } }
        @keyframes leaf-pop { to { transform:rotate(var(--a)) translateY(-74px) scale(1); } }
        @keyframes dot-hop { 0%,60%,100% { transform:translateY(0); } 30% { transform:translateY(-9px); } }
        @keyframes splash-away { to { opacity:0; visibility:hidden; } }
        /* The hero waits for the splash, then plays its entrance. */
        .splash-on:not(.splash-done) .enter > * { animation-play-state:paused; }

        /* Auto reveals for cards, photos and headings further down every page.
           Uses the `translate` property, so it never fights a card's own
           hover transform. Added by script only to things below the fold. */
        .js .rv { opacity:0; translate:0 18px; }
        .js .rv.is-in { opacity:1; translate:none;
            transition:opacity .6s cubic-bezier(.2,.7,.3,1) var(--d,0ms),
                       translate .7s cubic-bezier(.3,1.25,.5,1) var(--d,0ms); }

        /* Press: buttons dip a touch under the finger. */
        a.btn-saffron:active, a.bg-ink.rounded:active, a[data-trial-link]:active,
        button.filter:active, button.border:active, a.border.font-medium:active,
        .consent button:active { scale:.96; }

        /* Lightbox fades in, the photo springs up. */
        .lightbox.active { animation:lb-in .25s ease both; }
        .lightbox.active img { animation:lb-img .45s cubic-bezier(.3,1.4,.5,1) both; }
        @keyframes lb-in { from { opacity:0; } }
        @keyframes lb-img { from { opacity:0; transform:translateY(24px) scale(.94); } }

        /* 3. Hover and press. Photographs breathe inside their frame, cards
              lift, rows warm and step aside, links draw their underline. */
        .lift { transition:transform .55s var(--ease), box-shadow .55s ease; }
        .lift:hover { transform:translateY(-6px);
                      box-shadow:0 30px 50px -34px rgba(16,38,58,.45); }
        .zoom { overflow:hidden; }
        .zoom img { transition:transform 1.1s var(--ease); }
        .zoom:hover img, a:hover > .zoom img { transform:scale(1.05); }
        .row-step { transition:background .45s ease, padding-left .45s var(--ease); }
        .row-step:hover { background:var(--card); }
        @media (min-width:52rem) { .row-step:hover { padding-left:1.5rem; } }
        .ul-draw { text-decoration:none; background-image:linear-gradient(currentColor,currentColor);
                   background-repeat:no-repeat; background-position:0 100%;
                   background-size:0% 1px; transition:background-size .45s var(--ease); }
        .ul-draw:hover, .ul-draw:focus-visible { background-size:100% 1px; }

        /* A link sitting inside a run of text has to be distinguishable by
           more than its colour. The deepened indigo reads as only 1.55:1
           against body copy - well under the 3:1 the rule wants - so links in
           prose carry a permanent underline rather than relying on hue. */
        p a.text-blue, li a.text-blue, dd a.text-blue {
            text-decoration:underline; text-underline-offset:.17em;
            text-decoration-thickness:.055em;
            text-decoration-color:color-mix(in srgb, currentColor 45%, transparent);
            transition:text-decoration-color .35s ease;
        }
        p a.text-blue:hover, li a.text-blue:hover, dd a.text-blue:hover {
            text-decoration-color:currentColor;
        }

        /* 4. Page load. The first screen arrives in order rather than all at
              once. It runs from a visible resting state, so a reader who
              never gets the animation still sees a finished page. */
        @keyframes enter { from { opacity:0; transform:translateY(16px); } }
        .js .enter > * { animation:enter .9s var(--ease) both; }
        .js .enter > :nth-child(1) { animation-delay:.05s; }
        .js .enter > :nth-child(2) { animation-delay:.15s; }
        .js .enter > :nth-child(3) { animation-delay:.25s; }
        .js .enter > :nth-child(4) { animation-delay:.35s; }
        .js .enter > :nth-child(5) { animation-delay:.45s; }

        /* Ambient: a slow warm light behind the opening screen. */
        @keyframes breathe {
            from { transform:scale(1); opacity:.8; }
            to   { transform:scale(1.12) translate3d(-2%,2%,0); opacity:1; }
        }
        /* Photographs keep their own colour. A blue was blended over them to
           unify the set, and it cost more than it bought: the room's warmth -
           the wood, the lamps, the students' shirts - went flat slate, and the
           whole site read dull. All that is left is a gentle lift, which helps
           the few frames the tube light underexposed and changes no hue. */
        .grade { position:relative; }
        .grade > img, .grade > picture > img {
            filter:saturate(1.06) contrast(1.04) brightness(1.03);
        }
        /* A face wants even less than that. */
        .grade--portrait > picture > img { filter:saturate(1.02) contrast(1.02); }

        /* ---- the opening screen ------------------------------------------
           It used to be one photograph edge to edge with white type over a
           scrim. That meant the first thing a visitor met was a dark panel,
           and the headline could only ever be as light as the scrim allowed.
           It is near-white now: dark type on paper, the photograph placed
           beneath as a contained band. Nothing is scrimmed, so the room's own
           light carries the page and the headline is free to be large and
           thin, which is the whole look. */
        .hero { position:relative; isolation:isolate; }
        /* The only colour in the opening screen that is not a photograph: one
           wide, very weak wash of daylight behind the headline, keyed off the
           decorative blue.

           It is pinned to the section's own edges rather than centred at
           140vw. An absolutely positioned box wider than the viewport adds
           real scrollable width to the document: the first version of this
           put 120vw of scrollWidth on both home pages at every phone size.
           Its vertical offsets are in rem, not vw, so the glow stays behind
           the headline instead of riding up the page as the screen narrows. */
        .hero__wash {
            position:absolute; z-index:-1; pointer-events:none;
            left:0; right:0; top:-10rem; height:56rem;
            background:radial-gradient(62% 46% at 50% 50%,
                rgba(77,168,218,.13) 0%, rgba(77,168,218,.05) 42%, transparent 78%);
        }
        /* The measure for the headline. 19ch at d1 breaks into three lines on
           a desktop, which is the shape the size wants; Tamil needs more
           characters to fill the same width. */
        .hero h1 { max-width:19ch; }
        :lang(ta) .hero h1 { max-width:26ch; }

        /* The photograph, contained. Wide and letterbox on a desktop; nearer
           four-thirds on a phone, where 16:7 of a twelve-person room leaves
           nobody recognisable. */
        .hero__shot { position:relative; aspect-ratio:16/7;
                      border-radius:1.15rem; overflow:hidden;
                      box-shadow:0 40px 70px -48px rgba(16,38,58,.45); }
        @media (max-width:52rem) {
            .hero__shot { aspect-ratio:4/3; border-radius:.9rem; }
        }
        .hero__shot img { width:100%; height:100%; object-fit:cover; display:block;
                          transform:scale(1.03);
                          animation:slowpan 34s ease-in-out infinite alternate; }
        @keyframes slowpan { to { transform:scale(1.1) translate3d(0,-1.6%,0); } }

        /* ---- telling one block from another --------------------------
           Four different things on this site had settled into one shape: a
           hairline, a serif title on the left, grey text on the right. The
           timetable, the class list, the health grid and the journal index
           all looked alike, so nothing said which rows you could click and
           which were reference. These give each one its own form. */

        /* A card. White on a tinted band, so the band separates sections and
           the card separates items within one. Tinted pills only read on
           white, which is the other reason items that carry them sit here. */
        .card { background:var(--card); border:1px solid var(--line);
                border-radius:.9rem; }

        /* Pills carry the fact someone came for: who a batch suits, how long
           it runs, what a post is about. Measured on white: the blue pair is
           7.07:1 and the amber 5.31:1. They are near-invisible on the sand
           band (1.03:1), which is why they never sit directly on one. */
        .pill { display:inline-flex; align-items:center; gap:.3rem;
                padding:.2rem .6rem; border-radius:999px; white-space:nowrap;
                font-family:'DM Sans', system-ui, sans-serif;
                font-size:.78rem; font-weight:500; line-height:1.5; }
        .pill--blue  { background:#DCEAF6; color:#1A4367; }
        .pill--amber { background:#FBEFD9; color:#6B5230; }
        .pill--quiet { background:var(--sand); color:var(--muted); }
        .pill--solid { background:var(--blue); color:#fff; }

        /* A timetable row. The time is the thing people scan for, so it is
           set large and lining; everything else hangs off it. */
        .slot { display:flex; align-items:baseline; gap:.75rem 1rem;
                flex-wrap:wrap; padding:.95rem 1.1rem; border-radius:.6rem;
                transition:background .35s ease; }
        .slot + .slot { border-top:1px solid var(--line); }
        .slot__t { font-family:'DM Sans', system-ui, sans-serif;
                   font-size:1.0625rem; font-weight:500; color:var(--ink);
                   font-variant-numeric:lining-nums tabular-nums; }
        .slot__m { margin-left:auto; font-size:.8125rem; color:var(--muted); }
        .slot:hover { background:#F4F8FC; }
        /* On a narrow phone the time, the pill and the duration do not fit on
           one line, and the duration wrapped alone to the next one looking
           orphaned. Below 26rem the pill takes its own row instead, so the
           first line is always the two numbers. */
        @media (max-width:26rem) {
            .slot__m { order:2; }
            /* A zero-height item that fills the line forces the wrap. Giving
               the pill flex-basis:100% instead made the pill itself span the
               row, which looked like a banner rather than a label. */
            .slot::after { content:''; order:2; flex-basis:100%; height:0; }
            .slot .pill { order:3; }
        }
        /* The next class. A solid left edge rather than a tint alone, so it
           survives printing and colour filtering. Keyed off [data-next],
           which is what the page script actually sets - this was written as
           .slot--next first and silently never matched anything. */
        .slot[data-next] { background:#F2F8FD; box-shadow:inset 3px 0 0 var(--blue); }
        .slot[data-next] .slot__t { color:var(--blue); }

        /* A class in "what we teach", or a post in the journal: a tile you
           can click, which is what the hairline rows never looked like. */
        .tile { display:block; background:var(--card); border:1px solid var(--line);
                border-radius:.9rem; padding:1.35rem 1.4rem; height:100%;
                transition:border-color .35s ease, box-shadow .45s ease,
                           transform .45s var(--ease); }
        a.tile:hover, a.tile:focus-visible {
            border-color:#A9C6DE; transform:translateY(-3px);
            box-shadow:0 20px 34px -26px rgba(16,38,58,.45); }
        .tile__i { display:inline-flex; align-items:center; justify-content:center;
                   width:2.25rem; height:2.25rem; border-radius:.6rem;
                   background:#E7F0F8; color:var(--blue); margin-bottom:.9rem; }

        /* "Looking for something specific?": a column list of guides. */
        .guide-list { display:grid; grid-template-columns:1fr; column-gap:2rem;
                      border-top:1px solid var(--line); }
        @media (min-width:640px) { .guide-list { grid-template-columns:1fr 1fr; } }
        @media (min-width:1024px) { .guide-list { grid-template-columns:repeat(3,1fr); } }
        .guide-list li { border-bottom:1px solid var(--line); }
        .guide-link { display:flex; align-items:center; justify-content:space-between; gap:.75rem;
                      min-height:44px; padding:.55rem 0; font-size:15px; color:var(--ink);
                      transition:color .2s ease; }
        .guide-link svg { color:var(--muted); flex-shrink:0; transition:transform .25s ease, color .2s ease; }
        .guide-link:hover { color:var(--blue); }
        .guide-link:hover svg { color:var(--blue); transform:translateX(3px); }

        /* A class tile with its photograph. On a phone the picture sits small
           beside the text, so eight classes no longer take eight full screens;
           from two columns up it heads the tile instead. */
        .cls { display:grid; grid-template-columns:5.5rem 1fr; gap:1rem;
               align-items:start; padding:1rem; }
        .cls__img { display:block; aspect-ratio:1; border-radius:.6rem;
                    overflow:hidden; background:var(--sand); }
        .cls__img img { width:100%; height:100%; object-fit:cover; display:block; }
        .cls .text-d3 { font-size:1.35rem; }
        /* Long Tamil words must wrap inside the tile, never run past its edge. */
        .cls__b { min-width:0; }
        .cls h3, .cls p { overflow-wrap:break-word; }
        :lang(ta) .cls .text-d3 { font-size:1.2rem; }
        @media (min-width:640px) {
            .cls { display:flex; flex-direction:column; gap:0; padding:0; overflow:hidden; }
            .cls__img { aspect-ratio:3/2; border-radius:0; }
            .cls__b { padding:1.1rem 1.3rem .6rem; }
            .cls .text-d3 { font-size:clamp(1.45rem,2.05vw,1.8rem); }
            :lang(ta) .cls .text-d3 { font-size:clamp(1.2rem,1.45vw,1.4rem); }
        }

        /* The journal index. A thumbnail is the difference between a list of
           rows and a list of things to read. */
        .post { display:grid; grid-template-columns:7.5rem 1fr; gap:1.1rem;
                align-items:start; }
        @media (min-width:40rem) { .post { grid-template-columns:11rem 1fr; gap:1.5rem; } }
        .post__img { aspect-ratio:4/3; border-radius:.7rem; overflow:hidden;
                     background:var(--sand); }
        .post__img img { width:100%; height:100%; object-fit:cover; display:block;
                         transition:transform 1s var(--ease); }
        a.post:hover .post__img img { transform:scale(1.06); }
        a.post:hover .post__h { color:var(--blue); }
        .post__h { transition:color .3s ease; }
        /* The one featured post on the Upadesha index: photo beside the text. */
        .feature { display:grid; overflow:hidden; }
        @media (min-width:40rem) { .feature { grid-template-columns:1.1fr 1fr; } }
        .feature__img { display:block; aspect-ratio:4/3; overflow:hidden; }
        .feature__img img { width:100%; height:100%; object-fit:cover; display:block;
            transition:transform .6s cubic-bezier(.2,.7,.2,1); }
        a.feature:hover .feature__img img { transform:scale(1.04); }
        a.feature:hover .post__h { color:var(--blue); }

        /* Where am I. The nav marks the section currently under the reader on
           a long page; set by the observer in the page script, and purely
           additive - with no script the nav is exactly as it was. */
        .nav-link { position:relative; }
        .nav-link.is-on { color:var(--ink); }
        .nav-link.is-on::after {
            content:''; position:absolute; left:0; right:0; bottom:-.4rem;
            height:2px; border-radius:2px; background:var(--blue); }

        /* ---- parallax ----------------------------------------------------
           A photograph inside .par drifts against the page as it scrolls.
           The movement is one transform on the image, written by the page
           script from a single scroll listener, so it costs no layout and no
           repaint of anything else.

           The image is scaled up first. Without the extra height, moving it
           would expose the edge of its own frame at the top or bottom of the
           travel; 1.18 covers the largest offset the script will apply. */
        .par { overflow:hidden; }
        .par > img, .par > picture > img {
            transform:scale(1.18) translate3d(0,var(--par,0px),0);
            will-change:transform;
        }
        /* The hero photograph already drifts on its own. Parallax replaces
           that: two sources of movement on one image fight each other, and
           the slow pan is the one a reader never asked for. */
        .hero__shot.par img { animation:none; }

        @media (prefers-reduced-motion: reduce) {
            .par > img, .par > picture > img {
                transform:none !important; will-change:auto;
            }
        }


        /* A full-bleed class photograph with a separate, legible booking panel. */
        .studio-hero { padding-top:4rem; }
        .studio-hero__grid { display:grid; position:relative; isolation:isolate; }
        .studio-hero .hero__shot { grid-row:1; aspect-ratio:1.68; border-radius:0; box-shadow:none; }
        .studio-hero .hero__shot img { object-position:center 42%; }
        .studio-hero__copy { grid-row:2; background:var(--ink); padding:1.45rem 1.25rem 1.75rem; min-width:0; }
        .studio-hero .studio-hero__copy h1 { margin-inline:0; color:var(--paper); max-width:none;
            font-size:clamp(2.65rem, 8vw, 4.35rem); line-height:.98; }
        .studio-hero h1 span { display:block; color:var(--paper); }
        :lang(ta) .studio-hero .studio-hero__copy h1 { font-size:clamp(1.9rem, 5.6vw, 3.25rem); line-height:1.17; }
        .studio-hero .studio-hero__copy .lbl, .studio-hero .studio-hero__copy .lede { color:var(--line); }
        .studio-hero .lede { margin-inline:0; max-width:36ch; }
        .studio-hero .lbl { margin:0; }
        .studio-hero .studio-hero__primary { background:var(--paper); color:var(--ink); min-height:44px; }
        .studio-hero .studio-hero__primary:hover { background:var(--line); color:var(--ink); }
        .studio-hero .studio-hero__secondary { min-height:44px; color:var(--paper); display:inline-flex;
            align-items:center; text-decoration:underline; text-underline-offset:.28em; }
        .studio-hero__copy a:focus-visible { outline-color:var(--paper); }
        .studio-location-strip { background:var(--sand); border-bottom:1px solid var(--line); }
        .studio-location-strip__inner { display:grid; max-width:72rem; margin:0 auto; padding-inline:1.25rem; }
        .studio-location-strip__inner > li+li { border-top:1px solid var(--line); }
        .studio-location-strip__inner .card { border:0; border-radius:0; background:transparent; padding:.9rem 0 1rem; }
        @media (min-width:640px) {
            .studio-location-strip__inner { grid-template-columns:1fr 1fr; gap:1.5rem; padding-inline:2rem; }
            .studio-location-strip__inner > li+li { border-top:0; border-left:1px solid var(--line); padding-left:1.5rem; }
        }
        /* From 900px the copy and the photograph sit side by side. The navy
           panel used to be laid over the photo, where it covered the people
           in it; split, the class is seen whole and the copy keeps its own
           ground. The copy's left edge lines up with the page content below. */
        @media (min-width:900px) {
            .studio-hero__grid { grid-template-columns:minmax(0,1fr) minmax(0,1.15fr); }
            .studio-hero .hero__shot { grid-row:1; grid-column:2; aspect-ratio:auto;
                min-height:clamp(31rem,45vw,43rem); align-self:stretch; }
            /* The photo fills the whole row, so a longer Tamil heading that
               makes the copy taller never leaves a gap under the picture. */
            .studio-hero .hero__shot picture { position:absolute; inset:0; }
            .studio-hero .hero__shot img { object-position:50% 41%; }
            .studio-hero__copy { grid-row:1; grid-column:1; display:flex; flex-direction:column;
                justify-content:center;
                padding:clamp(2rem,3.5vw,3.5rem) clamp(1.75rem,3vw,3rem)
                        clamp(2rem,3.5vw,3.5rem) max(2rem, calc((100vw - 68rem)/2)); }
            .studio-hero .studio-hero__copy h1 { font-size:clamp(2.7rem,3.9vw,4.1rem); }
        }
        @media (prefers-reduced-motion:no-preference) {
            @keyframes studio-type-enter { from { transform:translateY(12px); } to { transform:translateY(0); } }
            .js .studio-hero .enter > * { animation-name:studio-type-enter; animation-duration:.72s; }
            .studio-hero .hero__shot picture { display:block; height:100%; animation:studio-photo-enter .95s var(--ease) both; }
            @keyframes studio-photo-enter { from { scale:1.045; } to { scale:1; } }
        }

        /* ---- Hero: dark and cinematic, photo never stretched ----
           The class photos are about 1280px wide. Laid full-screen on a laptop
           they were blown up two to three times on a sharp screen and read as
           pixelated. So the photo is shown at a size the file can fill: full
           width at its own 4:3 shape on a phone, a framed picture beside the
           copy on a laptop. The navy ground and the saffron glow keep the
           dark, cinematic feel. */
        .studio-hero { padding-top:4rem; background:var(--ink); }
        .studio-hero__grid { grid-template-columns:minmax(0,1fr) !important; background:var(--ink); }
        .studio-hero .hero__shot { grid-row:1 !important; grid-column:1 !important; aspect-ratio:4/3 !important;
            min-height:0 !important; height:auto !important; border-radius:0; box-shadow:none; }
        .studio-hero .hero__shot picture { position:absolute; inset:0; }
        .studio-hero .hero__shot img { object-fit:cover; object-position:center; transform:none !important; }
        .studio-hero .hero__shot::after { content:""; position:absolute; inset:0; pointer-events:none;
            background:linear-gradient(180deg, rgba(6,20,34,0) 62%, rgba(6,20,34,.85) 100%); }
        .studio-hero__copy { grid-row:2 !important; grid-column:1 !important; position:relative; z-index:1;
            background:transparent !important; padding:.4rem 1.25rem 2.25rem; }
        .studio-hero .studio-hero__copy .lede { color:rgba(250,252,254,.88); }
        @media (min-width:900px) {
            .studio-hero { padding-top:0; }
            .studio-hero__grid { grid-template-columns:minmax(0,1fr) minmax(0,1.05fr) !important;
                align-items:center; gap:clamp(2rem,4vw,4rem);
                max-width:76rem; margin-inline:auto;
                padding:clamp(6.5rem,10vh,8rem) clamp(1.75rem,3vw,3rem) clamp(3rem,6vh,4.5rem); }
            .studio-hero .hero__shot { grid-row:1 !important; grid-column:2 !important;
                width:100%; max-width:40rem; justify-self:end; align-self:center !important; border-radius:1.25rem;
                box-shadow:0 0 0 1px rgba(255,140,40,.35), 0 30px 80px -30px rgba(255,120,20,.45),
                           0 40px 70px -40px rgba(0,0,0,.6); }
            .studio-hero .hero__shot::after { background:none; }
            .studio-hero__copy { grid-row:1 !important; grid-column:1 !important; align-self:center;
                display:block; padding:0; }
            .studio-hero .studio-hero__copy h1 { font-size:clamp(2.9rem,4.4vw,4.8rem); }
            :lang(ta) .studio-hero .studio-hero__copy h1 { font-size:clamp(2.1rem,3vw,3.2rem); }
            .studio-hero__copy > * { max-width:36rem; }
        }
        @media (prefers-reduced-motion:no-preference) {
            /* A short settle as the page opens. Kept small: a big zoom-in is
               the same stretching this layout exists to avoid. */
            .studio-hero .hero__shot picture { animation:cine-pull 1.4s cubic-bezier(.2,.7,.2,1) both; }
            @keyframes cine-pull { from { scale:1.04; opacity:.4; } to { scale:1; opacity:1; } }
        }

        /* The original photos keep their natural proportions in the moving rail. */
        .studio-reel { position:relative; margin-top:1.15rem; }
        @media (min-width:1100px) {
            .studio-reel__track { margin-right:calc((100% - 100vw)/2 + 1rem); }
        }
        .studio-reel__hint { margin:0 0 .75rem; font-size:.875rem; color:var(--muted); }
        .studio-reel__track { --reel-photo-height:clamp(11rem, 22vw, 18.5rem);
            display:flex; align-items:center; gap:clamp(.6rem, 1.5vw, 1rem);
            padding:.3rem .3rem .55rem; overflow-x:auto; overscroll-behavior-x:contain;
            scroll-behavior:auto; outline-offset:4px; }
        .studio-reel__track[data-moving] { scrollbar-width:none; }
        .studio-reel__track[data-moving]::-webkit-scrollbar { display:none; }
        .studio-reel__track .gallery-item { flex:0 0 auto;
            width:min(calc(var(--reel-photo-height) * var(--photo-ratio)), 79vw);
            padding:0; border:0; background:none; border-radius:.7rem; overflow:hidden;
            cursor:zoom-in; }
        .studio-reel__track[data-dragging], .studio-reel__track[data-dragging] .gallery-item {
            cursor:grabbing; user-select:none;
        }
        .studio-reel__track .studio-reel__image { display:block; width:100%; height:auto;
            transition:scale .35s var(--ease); }
        @media (hover:hover) and (prefers-reduced-motion:no-preference) {
            .studio-reel__track .gallery-item:hover .studio-reel__image { scale:1.025; }
        }
        .studio-reel__pause { position:absolute; right:0; top:0; z-index:2; min-height:44px;
            background:var(--paper); color:var(--ink); border:1px solid var(--line); padding:0 .7rem; border-radius:.35rem; }
        .studio-reel__pause:not(:focus) { clip-path:inset(50%); pointer-events:none; }


        /* The scroll cue: a quiet second action beside the primary one. The
           chevron nudges on its own so the pair reads as "there is more
           below" rather than as two buttons of equal weight. */
        .cue { display:inline-flex; align-items:center; gap:.45rem; }
        .cue svg { animation:nudge 2.6s ease-in-out infinite; }
        @keyframes nudge { 0%,100% { transform:translateY(0); }
                           50%     { transform:translateY(4px); } }

        /* Same idea for the one band where copy sits over a photograph: the
           text is a column on the left, so the cover is heaviest there and
           thins out across the frame, instead of a flat 70% over everything. */
        .cta-scrim { position:absolute; inset:0;
            background:linear-gradient(100deg, rgba(6,20,34,.88) 0%, rgba(6,20,34,.74) 38%,
                       rgba(6,20,34,.40) 70%, rgba(6,20,34,.22) 100%); }

        .glow { position:absolute; pointer-events:none; border-radius:50%;
                background:radial-gradient(closest-side, rgba(77,168,218,.28), transparent 70%);
                animation:breathe 20s ease-in-out infinite alternate; }

        /* One tap rule. Buttons look like buttons, tappable cards carry an
           arrow badge and press down, links are underlined, and tags that do
           nothing look flat. Tap targets are 44px or more. */
        :root { --arrow: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23A84300' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12h14M13 6l6 6-6 6'/%3E%3C/svg%3E");
                --zoom: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23A84300' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='11' cy='11' r='7'/%3E%3Cpath d='m20 20-3.5-3.5M11 8v6M8 11h6'/%3E%3C/svg%3E"); }

        a.tile, a.post, a.feature { transition:transform .18s var(--ease), border-color .2s, box-shadow .2s; }
        a.tile:hover, a.post:hover, a.feature:hover { border-color:var(--saffron); }
        a.tile:active, a.post:active, a.feature:active, a.group.block:active { transform:scale(.985); }

        a.post > span:last-child::after, a.feature > span:last-child::after {
            content:"Read →"; display:inline-flex; align-items:center; margin-top:.75rem;
            min-height:36px; padding:0 .85rem; border-radius:999px;
            border:1.5px solid var(--saffron); color:var(--saffron-deep);
            background:rgba(255,106,0,.08); font-size:13px; font-weight:600; }
        a.post:lang(ta) > span:last-child::after, a.feature:lang(ta) > span:last-child::after { content:"படிக்க →"; }
        a.post:hover > span:last-child::after, a.feature:hover > span:last-child::after { background:var(--saffron); color:#fff; }

        a.group.block { position:relative; padding-right:3.4rem; }
        a.group.block::after {
            content:""; position:absolute; right:.35rem; top:50%; width:2.25rem; height:2.25rem;
            margin-top:-1.125rem; border-radius:999px; border:1.5px solid var(--saffron);
            background:rgba(255,106,0,.08) var(--arrow) center / 1.05rem no-repeat;
            transition:transform .2s var(--ease), background-color .2s; }
        a.group.block:hover::after { transform:translateX(3px); background-color:rgba(255,106,0,.18); }

        .tile.cls { position:relative; transition:transform .18s var(--ease), border-color .2s; }
        .tile.cls:hover, .tile.cls:has(.cls-ask:focus-visible) { border-color:var(--saffron); }
        .tile.cls:has(.cls-ask:active) { transform:scale(.985); }
        .cls-ask { display:inline-flex; align-items:center; gap:.4rem; min-height:44px;
            margin-top:.85rem; padding:0 1rem; border-radius:999px; font-size:14px; }
        .cls-ask::after { content:""; position:absolute; inset:0; border-radius:inherit; }

        .gallery-item { position:relative; }
        .gallery-item::after {
            content:""; position:absolute; right:.6rem; bottom:.6rem; width:2.25rem; height:2.25rem;
            border-radius:999px; background:rgba(255,253,248,.92) var(--zoom) center / 1.1rem no-repeat;
            box-shadow:0 2px 10px rgba(6,20,34,.25); pointer-events:none; }

        .pill { border-radius:.4rem; box-shadow:none; cursor:default; }

        main select { appearance:none; -webkit-appearance:none; min-height:44px;
            padding-right:2.4rem; border:1.5px solid rgba(255,106,0,.55); border-radius:.6rem;
            background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23A84300' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E") right .75rem center / 1.1rem no-repeat;
            cursor:pointer; }
        main select:focus-visible { outline:2px solid var(--saffron); outline-offset:2px; }

        nav[aria-label="Breadcrumb"] a, a.inline-block.py-1[class*="hover:text-ink"] {
            color:var(--saffron-deep); text-decoration:underline; text-decoration-color:var(--saffron);
            text-decoration-thickness:1.5px; text-underline-offset:3px; }

        @media (prefers-reduced-motion: reduce) {
            html, .rev-track { scroll-behavior:auto; }
            .js .reveal { opacity:1 !important; transform:none !important; }
            .js .rv { opacity:1 !important; translate:none !important; }
            .splash { display:none !important; }
            .lightbox.active, .lightbox.active img { animation:none; }
            .mobile-menu-panel, .mobile-menu.open .mobile-menu-panel, .consent.is-open { transition:none; }
            .js .enter > * { animation:none !important; }
            @view-transition { navigation: none; }
            *, *::before, *::after {
                animation-duration:.01ms !important; animation-iteration-count:1 !important;
                transition-duration:.01ms !important;
            }
        }
"""


def head(*, title, desc, path, schema, preload=None, preload_srcset=None,
         preload_sizes=None, og_img="og-image.jpg", lang="en", alt=None, pre_path="",
         og_width=1200, og_height=630):
    """`lang` is the page's own language; `alt` the same page in the other one,
    as (lang, path). `pre_path` prefixes every asset URL - the Tamil pages live
    a directory down, so they address assets from the root."""
    url = f"{BASE}/{path}" if path else f"{BASE}/"
    if preload and preload_srcset:
        # Preload the same candidate <picture> will choose, or the phone fetches
        # the 1280px file and then the 640px one.
        pre = (f'\n    <link rel="preload" as="image" href="{preload}"'
               f'\n          imagesrcset="{preload_srcset}" imagesizes="{preload_sizes}"'
               f' type="image/webp" fetchpriority="high">')
    elif preload:
        pre = (f'\n    <link rel="preload" as="image" href="{preload}" '
               f'type="image/webp" fetchpriority="high">')
    else:
        pre = ""
    # hreflang has to be reciprocal - both versions naming both - or Google
    # treats the pair as unrelated duplicates. x-default points at English.
    alts = ""
    if alt:
        alt_lang, alt_path = alt
        alt_url = f"{BASE}/{alt_path}" if alt_path else f"{BASE}/"
        en_url = url if lang == "en" else alt_url
        alts = (f'\n    <link rel="alternate" hreflang="{lang}-IN" href="{url}">'
                f'\n    <link rel="alternate" hreflang="{alt_lang}-IN" href="{alt_url}">'
                f'\n    <link rel="alternate" hreflang="x-default" href="{en_url}">')
    extra_css = TAMIL_FACE if lang == "ta" else ""
    trial_css = '\n    <link rel="stylesheet" href="/home-trial.css">' if path in ("", "ta/index.html") else ""
    tamil_pre = ('\n    <link rel="preload" href="/noto-tamil.woff2" as="font" '
                 'type="font/woff2" crossorigin>') if lang == "ta" else ""
    locale = "ta_IN" if lang == "ta" else "en_IN"
    # Copy written for HTML carries entities - &mdash;, &nbsp;, &rsquo;. They
    # are right in markup and wrong here: a JSON string is data, so Google
    # reads the six characters "&mdash;" rather than a dash. Seven pages were
    # shipping FAQ answers and descriptions that way. Decoding here fixes
    # every page at once and stops the next one reintroducing it, which is
    # why it is not done at each call site.
    def plain(v):
        if isinstance(v, str):
            return _html.unescape(v)
        if isinstance(v, list):
            return [plain(x) for x in v]
        if isinstance(v, dict):
            return {k: plain(x) for k, x in v.items()}
        return v

    payload = json.dumps(plain(schema), indent=2, ensure_ascii=False)
    assert json.loads(payload)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">


    <title>{title}</title>
    <meta name="description" content="{desc}">
    <link rel="canonical" href="{url}">{alts}
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
    <meta name="theme-color" content="#FAFCFE">

    <meta name="geo.region" content="IN-TN">
    <meta name="geo.placename" content="New Perungalathur, Chennai">
    <meta name="geo.position" content="12.8938068;80.1131382">
    <meta name="ICBM" content="12.8938068, 80.1131382">

    <meta property="og:type" content="website">
    <meta property="og:site_name" content="Happy Yogis Yoga Centre">
    <meta property="og:locale" content="{locale}">
    <meta property="og:url" content="{url}">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{desc}">
    <meta property="og:image" content="{BASE}/{og_img}">
    <meta property="og:image:width" content="{og_width}">
    <meta property="og:image:height" content="{og_height}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{desc}">
    <meta name="twitter:image" content="{BASE}/{og_img}">

    <link rel="icon" href="{pre_path}favicon.ico" sizes="any">
    <link rel="icon" type="image/png" sizes="32x32" href="{pre_path}favicon-32.png">
    <link rel="icon" type="image/png" sizes="16x16" href="{pre_path}favicon-16.png">
    <link rel="apple-touch-icon" href="{pre_path}apple-touch-icon.png">
    <link rel="manifest" href="{pre_path}site.webmanifest">

    <link rel="preload" href="/dm-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
    <link rel="preload" href="/cormorant.woff2" as="font" type="font/woff2" crossorigin>{tamil_pre}{pre}

    <script>(function(d){{d.className+=' js';try{{if(!sessionStorage.getItem('hy-splash')&&!matchMedia('(prefers-reduced-motion: reduce)').matches){{sessionStorage.setItem('hy-splash','1');d.className+=' splash-on';window.__hyS=performance.now();}}}}catch(e){{}}}})(document.documentElement);</script>
    <style>{CSS}{extra_css}    </style>{trial_css}


    <script type="application/ld+json">
{payload}
    </script>
</head>
"""


# The journal's name. HTML gets a typographic apostrophe; titles, meta and
# JSON-LD get the plain one, because those are read as data.

JOURNAL = "Yogi&rsquo;s Upadesha"
JOURNAL_PLAIN = "Yogi's Upadesha"

NAV_LINKS = [
    ("/#schedule", "Schedule"),
    ("/#classes", "Classes"),
    ("/#teacher", "Teacher"),
    ("/#studio", "Studio"),
    ("blog.html", JOURNAL),
    ("/#visit", "Visit"),
]


# Default nav wording. A translation passes its own, so the markup, the element
# ids and the classes the script binds to all stay in one place - a second
# language cannot drift away from the behaviour the way a hand-copied nav does.
# Tamil sets wider than Latin at the same size, and the nav carries six links,
# a toggle, a phone number and a button. Tamil holds the number back to xl so
# nothing wraps; it is still in the footer, the visit panel and the mobile menu.
NAV_WORDS = dict(skip="Skip to main content", menu="Menu", open_menu="Open menu",
                 phone_cls="hidden sm:inline-flex",
                 close_menu="Close menu", trial="Book a trial",
                 trial_full="Book a 2-day trial",
                 switch=None, switch_href=None, switch_lang=None)


# First page of a visit only (the head script sets splash-on once per
# session, never with reduced motion). The logo is a CSS background so it is
# only downloaded when the splash actually shows. A CSS fallback hides it at
# 1.6s even if no script runs, so it can never get stuck over the page.
SPLASH = """    <div class="splash" aria-hidden="true">
        <div class="splash__mark">
            <svg class="splash__ring" viewBox="0 0 132 132" focusable="false"><circle cx="66" cy="66" r="62"/></svg>
            <span class="splash__logo"></span>
            <i class="splash__leaf" style="--a:-70deg;--t:.32s"></i><i class="splash__leaf" style="--a:-20deg;--t:.38s"></i>
            <i class="splash__leaf" style="--a:30deg;--t:.44s"></i><i class="splash__leaf" style="--a:150deg;--t:.5s"></i>
            <i class="splash__leaf" style="--a:200deg;--t:.56s"></i><i class="splash__leaf" style="--a:250deg;--t:.62s"></i>
        </div>
        <div class="splash__dots"><i></i><i></i><i></i></div>
    </div>
"""


def nav(home=False, words=None, links_data=None, trial_msg=None,
        lang="en", alt_href=None):
    W = dict(NAV_WORDS, **(words or {}))
    data = links_data if links_data is not None else NAV_LINKS

    def href(h):
        return h.replace("index.html", "") if home and h.startswith("index.html#") else h

    links = "\n".join(
        f'                    <a href="{href(h)}" class="nav-link text-[13.5px] text-ink/70 hover:text-ink transition-colors">{t}</a>'
        for h, t in data)
    mlinks = "\n".join(
        f'                <a href="{href(h)}" class="mobile-link block px-6 py-3.5 text-[17px] text-ink border-b border-line hover:bg-sand transition-colors">{t}</a>'
        for h, t in data)
    # Two states, both always visible, so a visitor can see the other language
    # exists rather than having to discover a one-way link. Rendered only when
    # alt_href is set - i.e. only where a counterpart page really exists, the
    # same condition that decides whether hreflang is emitted.
    toggle = mtoggle = ""
    if alt_href:
        en_href = alt_href if lang == "ta" else "#"
        ta_href = alt_href if lang == "en" else "#"
        def side(code, label, href, cls, active):
            if active:
                return f'<span aria-current="true" class="{cls}">{label}</span>'
            return (f'<a href="{href}" hreflang="{code}" lang="{code}" class="{cls}">'
                    f'{label}</a>')
        en = side("en", "EN", en_href, "", lang == "en")
        ta = side("ta", "&#2980;&#2990;&#3007;&#2996;&#3021;", ta_href, "lang-ta", lang == "ta")
        toggle = ('\n                    <span class="lang-toggle" role="group" aria-label="Language">'
                  f'{en}{ta}</span>')
        mtoggle = ('\n                <div class="px-6 py-4 border-b border-line">'
                   '<span class="lang-toggle" role="group" aria-label="Language">'
                   f'{en}{ta}</span></div>')
    links += toggle
    mlinks += mtoggle
    # English pages canonicalise the homepage as "/", so linking it as
    # index.html created a second crawlable URL for the same page. Tamil
    # keeps the relative form, which resolves to /ta/index.html - its own
    # canonical.
    home_href = "#main" if home else ("index.html" if lang == "ta" else "/")

    return SPLASH + f"""    <a href="#main" class="skip-link">{W["skip"]}</a>

    <header>
      <nav id="navbar" aria-label="Primary" class="glass-bar fixed top-0 inset-x-0 z-50 border-b border-transparent transition-colors">
        <div class="max-w-6xl mx-auto px-5 sm:px-8">
            <div class="flex items-center justify-between h-16">
                <a href="{home_href}" class="flex items-center gap-2.5 shrink-0">
                    <picture><source srcset="/logo.webp" type="image/webp">
                    <img src="/logo.png" alt="" width="40" height="45" class="w-8 h-auto"></picture>
                    <span class="display text-[17px] text-ink">Happy Yogis</span>
                </a>

                <div class="hidden lg:flex items-center gap-4 2xl:gap-7 whitespace-nowrap">
{links}
                </div>

                <div class="flex items-center gap-2">
                    <a href="{PHONE_HREF}" class="{W['phone_cls']} items-center gap-1.5 text-[13.5px] font-medium text-ink px-3 py-2 hover:text-blue transition-colors">
                        {icon('phone', 'w-4 h-4')}{PHONE_TEXT}
                    </a>
                    <a href="{'#enquire' if home else 'index.html#enquire'}" class="btn-saffron hidden sm:inline-flex items-center px-4 py-2 text-[13.5px] rounded">
                        {W["trial"]}
                    </a>
                    <button id="menu-btn" type="button" aria-label="{W["open_menu"]}" aria-expanded="false" aria-controls="mobile-menu"
                            class="lg:hidden -mr-2 p-2 text-ink">{icon('menu', 'w-6 h-6')}</button>
                </div>
            </div>
        </div>
      </nav>
    </header>

    <div id="mobile-menu" class="mobile-menu lg:hidden" role="dialog" aria-modal="true" aria-label="Menu" aria-hidden="true">
        <div class="mobile-menu-panel">
            <div class="flex items-center justify-between px-6 h-16 border-b border-line">
                <span class="display text-[17px] text-ink">{W["menu"]}</span>
                <button id="menu-close" type="button" aria-label="{W["close_menu"]}" class="-mr-2 p-2 text-ink">{icon('x', 'w-6 h-6')}</button>
            </div>
            <nav aria-label="Mobile" class="flex-1 overflow-y-auto">
{mlinks}
            </nav>
            <div class="p-5 space-y-2.5 border-t border-line">
                <a href="{('' if home else 'index.html')}#enquire" class="mobile-link flex items-center justify-center w-full px-5 py-3.5 bg-ink text-white font-medium rounded">
                    {W["trial_full"]}
                </a>
                <a href="{PHONE_HREF}" class="mobile-link flex items-center justify-center gap-2 w-full px-5 py-3.5 border border-line text-ink font-medium rounded">
                    {icon('phone', 'w-4 h-4')}{PHONE_TEXT}
                </a>
            </div>
        </div>
    </div>
"""



def analytics_settings(tamil=False):
    label = "Google Analytics, Microsoft Clarity-ஐ அனுமதிக்கவும்" if tamil else "Allow Google Analytics and Microsoft Clarity"
    privacy = "தனியுரிமைக் கொள்கை" if tamil else "Privacy details"
    path = "/ta/privacy-policy.html" if tamil else "/privacy-policy.html"
    return f"""<div id="analytics-settings" data-analytics-settings data-enhanced hidden
        class="mx-auto flex max-w-6xl flex-wrap gap-4 px-5 pb-5 text-sm text-white sm:px-8">
        <label class="inline-flex min-h-[44px] cursor-pointer items-center gap-2">
            <input type="checkbox" class="h-4 w-4">{label}
        </label>
        <a href="{path}#analytics" class="inline-flex min-h-[44px] items-center underline">{privacy}</a>
    </div>"""


def consent_banner(tamil=False):
    """The first-visit prompt for the analytics opt-in. Shown by
    site-interactions.js only while no choice is stored; the footer switch
    stays as the way to change it later. Both buttons carry equal weight."""
    if tamil:
        name, privacy, path = "பகுப்பாய்வு அனுமதி", "தனியுரிமைக் கொள்கை", "/ta/privacy-policy.html"
        text = ("இணையதளம் எப்படிப் பயன்படுத்தப்படுகிறது என்பதை அறிய Google Analytics, "
                "Microsoft Clarity-ஐப் பயன்படுத்த விரும்புகிறோம். Clarity கிளிக், ஸ்க்ரோல் "
                "செயல்களைப் பதிவு செய்யும். நீங்கள் அனுமதித்தால் மட்டுமே இவை இயங்கும்.")
        decline, allow = "வேண்டாம்", "அனுமதி"
    else:
        name, privacy, path = "Analytics choice", "Privacy details", "/privacy-policy.html"
        text = ("May we use Google Analytics and Microsoft Clarity to see how visitors use "
                "this site? Clarity records clicks and scrolling. Neither runs unless you allow it.")
        decline, allow = "No thanks", "Allow"
    button = ("min-h-[44px] flex-1 sm:flex-none px-5 rounded border border-ink "
              "text-sm font-medium text-ink hover:bg-sand transition-colors")
    return f"""    <section data-consent-banner hidden aria-label="{name}" class="consent">
        <div class="mx-auto flex max-w-6xl flex-col gap-3 px-5 py-4 sm:flex-row sm:items-center sm:gap-8 sm:px-8">
            <p class="text-sm leading-relaxed text-ink/80">{text}
                <a href="{path}#analytics" class="underline text-ink">{privacy}</a></p>
            <div class="flex flex-wrap shrink-0 gap-3">
                <button type="button" data-consent="declined" class="{button}">{decline}</button>
                <button type="button" data-consent="allowed" class="{button}">{allow}</button>
            </div>
        </div>
    </section>
"""


def footer():
    return f"""    <footer class="bg-ink text-white/65 mt-px">
        <div class="max-w-6xl mx-auto px-5 sm:px-8 py-14">
            <div class="grid gap-10 sm:grid-cols-2 lg:grid-cols-4">
                <div class="lg:col-span-2">
                    <div class="flex items-center gap-2.5 mb-4">
                        <picture><source srcset="/logo.webp" type="image/webp">
                        <img src="/logo.png" alt="" width="40" height="45" class="w-8 h-auto"></picture>
                        <span class="display text-[17px] text-white">Happy Yogis Yoga Centre</span>
                    </div>
                    <address class="not-italic text-sm leading-relaxed">
                        SSM Nagar, New Perungalathur<br>Chennai, Tamil Nadu 600063<br>
                        <a href="{PHONE_HREF}" class="inline-block py-1 text-white hover:text-sky transition-colors">{PHONE_TEXT}</a>
                    </address>
                    <p class="mt-4 text-sm">Monday to Friday, 5:30 am to 7:00 pm.<br>Closed Saturday, Sunday and public holidays.</p>
                    <p class="mt-4 text-sm">Two centres, both in New Perungalathur:<br>
                       SSM Nagar, and the yoga room at Tower&nbsp;20, Park&nbsp;63.</p>
                </div>

                <nav aria-labelledby="f-site">
                    <h2 id="f-site" class="text-white font-medium text-sm mb-4">The centre</h2>
                    <ul class="space-y-0.5 text-sm">
                        <li><a href="/#schedule" class="inline-block py-1 hover:text-sky transition-colors">Batch schedule</a></li>
                        <li><a href="/#classes" class="inline-block py-1 hover:text-sky transition-colors">What we teach</a></li>
                        <li><a href="/#teacher" class="inline-block py-1 hover:text-sky transition-colors">Your teacher</a></li>
                        <li><a href="/#studio" class="inline-block py-1 hover:text-sky transition-colors">Photos</a></li>
                        <li><a href="blog.html" class="inline-block py-1 hover:text-sky transition-colors">{JOURNAL}</a></li>
                        <li><a href="faq.html" class="inline-block py-1 hover:text-sky transition-colors">Questions</a></li>
                        <li><a href="reviews.html" class="inline-block py-1 hover:text-sky transition-colors">What students say</a></li>
                    </ul>
                </nav>

                <nav aria-labelledby="f-areas">
                    <h2 id="f-areas" class="text-white font-medium text-sm mb-4">Areas we teach</h2>
                    <ul class="space-y-0.5 text-sm">
                        <li><a href="yoga-classes-perungalathur.html" class="inline-block py-1 hover:text-sky transition-colors">Yoga classes in Perungalathur</a></li>
                        <li><a href="yoga-classes-tambaram.html" class="inline-block py-1 hover:text-sky transition-colors">Yoga classes near Tambaram</a></li>
                        <li><a href="/#visit" class="inline-block py-1 hover:text-sky transition-colors">Visit the centre</a></li>
                    </ul>
                </nav>
            </div>

            <div class="mt-12 pt-6 border-t border-white/10 flex flex-col sm:flex-row gap-3 sm:items-center sm:justify-between text-xs">
                <p>&copy; 2026 Happy Yogis Yoga Centre.</p>
                <p class="flex gap-5">
                    <a href="privacy-policy.html" class="inline-block py-1 hover:text-sky transition-colors">Privacy Policy</a>
                    <a href="terms-of-service.html" class="inline-block py-1 hover:text-sky transition-colors">Terms &amp; Conditions</a>
                </p>
            </div>
        </div>
    {analytics_settings()}
    </footer>

{consent_banner()}
    <aside aria-label="Quick contact" class="quick-contact">
        <a href="{wa('Hello Happy Yogis! I would like to know more about your yoga classes.')}" target="_blank" rel="noopener"
           class="fixed bottom-5 right-5 z-40 inline-flex items-center gap-2 pl-3.5 pr-4 py-3 rounded-full bg-[#17843F] text-white text-sm font-medium hover:bg-[#126B33] transition-colors"
           aria-label="Chat with Happy Yogis on WhatsApp">
            {icon('message-circle', 'w-5 h-5')}<span class="hidden sm:inline">WhatsApp</span>
        </a>
    </aside>


"""


SCRIPT = """    <script>
    (function () {
        'use strict';

        var navbar = document.getElementById('navbar');
        var ticking = false;
        window.addEventListener('scroll', function () {
            if (ticking) return;
            ticking = true;
            requestAnimationFrame(function () {
                navbar.classList.toggle('nav-scrolled', window.scrollY > 8);
                ticking = false;
            });
        }, { passive: true });

        /* Parallax. One listener, one rAF, one transform per image, and only
           for images actually on screen - the observer keeps the loop from
           touching anything it cannot see. Honours prefers-reduced-motion by
           never starting, so the CSS fallback is belt and braces.

           The offset is computed from how far the frame's centre sits from
           the viewport's centre, which makes the movement symmetric: the
           image is centred in its frame exactly when the frame is centred on
           screen, so nobody sees it mid-drift at rest. */
        (function () {
            if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
            var frames = [].slice.call(document.querySelectorAll('.par'));
            if (!frames.length) return;
            var live = [], ticking = false;
            var io = new IntersectionObserver(function (entries) {
                entries.forEach(function (e) {
                    var i = live.indexOf(e.target);
                    if (e.isIntersecting && i < 0) live.push(e.target);
                    else if (!e.isIntersecting && i >= 0) live.splice(i, 1);
                });
                if (live.length) place();
            }, { rootMargin: '10% 0px' });
            frames.forEach(function (f) { io.observe(f); });

            /* How far the image may travel, in px. Kept well inside what the
               1.18 scale affords at any frame height we use. */
            var RANGE = 42;

            function place() {
                var mid = window.innerHeight / 2;
                live.forEach(function (f) {
                    var r = f.getBoundingClientRect();
                    var off = ((r.top + r.height / 2) - mid) / mid;   // -1 .. 1
                    if (off > 1) off = 1; else if (off < -1) off = -1;
                    f.style.setProperty('--par', (off * RANGE).toFixed(1) + 'px');
                });
                ticking = false;
            }
            function onScroll() {
                if (ticking || !live.length) return;
                ticking = true;
                requestAnimationFrame(place);
            }
            window.addEventListener('scroll', onScroll, { passive: true });
            window.addEventListener('resize', onScroll, { passive: true });
            place();
        })();

        /* Which section am I in. The home page is long; without this the nav
           is six links that never say where you are. Matched by href, so a
           link to another page is simply never a candidate and the whole
           thing no-ops on pages that have none of these sections. */
        (function () {
            var links = [].slice.call(document.querySelectorAll('.nav-link'));
            var pairs = [];
            links.forEach(function (a) {
                var hash = (a.getAttribute('href') || '').split('#')[1];
                if (!hash) return;
                var el = document.getElementById(hash);
                if (el) pairs.push({ link: a, el: el });
            });
            if (!pairs.length || !('IntersectionObserver' in window)) return;
            var seen = {};
            var io = new IntersectionObserver(function (entries) {
                entries.forEach(function (e) { seen[e.target.id] = e.isIntersecting; });
                var on = null;
                for (var i = 0; i < pairs.length; i++) {
                    if (seen[pairs[i].el.id]) { on = pairs[i].link; break; }
                }
                pairs.forEach(function (p) {
                    p.link.classList.toggle('is-on', p.link === on);
                });
            }, { rootMargin: '-45% 0px -50% 0px' });
            pairs.forEach(function (p) { io.observe(p.el); });
        })();

        /* Keep Tab inside an open modal dialog. */
        function focusables(root) {
            return Array.prototype.filter.call(
                root.querySelectorAll('a[href],button:not([disabled]),input,select,textarea,[tabindex]:not([tabindex="-1"])'),
                function (el) { return el.offsetWidth > 0 || el.offsetHeight > 0 || el === document.activeElement; });
        }
        function makeTrap(root) {
            return function (e) {
                if (e.key !== 'Tab') return;
                var f = focusables(root);
                if (!f.length) return;
                var first = f[0], last = f[f.length - 1];
                if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
                else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
            };
        }

        /* ---------- mobile menu ---------- */
        var menu = document.getElementById('mobile-menu');
        var mBtn = document.getElementById('menu-btn');
        var mClose = document.getElementById('menu-close');
        var lastFocus = null;
        var menuTrap = makeTrap(menu);
        function openMenu() {
            lastFocus = document.activeElement;
            document.addEventListener('keydown', menuTrap, true);
            menu.classList.add('open');
            document.querySelector('main').inert = true;
            menu.setAttribute('aria-hidden', 'false');
            mBtn.setAttribute('aria-expanded', 'true');
            document.body.style.overflow = 'hidden';
            mClose.focus();
        }
        function closeMenu() {
            document.removeEventListener('keydown', menuTrap, true);
            menu.classList.remove('open');
            document.querySelector('main').inert = false;
            menu.setAttribute('aria-hidden', 'true');
            mBtn.setAttribute('aria-expanded', 'false');
            document.body.style.overflow = '';
            if (lastFocus) lastFocus.focus();
        }
        mBtn.addEventListener('click', openMenu);
        mClose.addEventListener('click', closeMenu);
        menu.addEventListener('click', function (e) { if (e.target === menu) closeMenu(); });
        menu.querySelectorAll('.mobile-link').forEach(function (a) { a.addEventListener('click', closeMenu); });

        /* ---------- gallery lightbox ---------- */
        var lb = document.getElementById('lightbox');
        if (lb) {
            var lbImg = document.getElementById('lightbox-img');
            var lbClose = document.getElementById('lightbox-close');
            var BLANK = 'data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==';
            var opener = null;
            var lbTrap = makeTrap(lb);
            var webpOK = (function () {
                var c = document.createElement('canvas');
                return !!(c.getContext && c.toDataURL('image/webp').indexOf('data:image/webp') === 0);
            })();
            var tiles = Array.from(document.querySelectorAll('.gallery-item'));
            var caption = lb.querySelector('[data-caption-output]');
            var prev = lb.querySelector('[data-photo-prev]');
            var next = lb.querySelector('[data-photo-next]');
            var active;

            function showPhoto(tile) {
                active = tile;
                lbImg.src = tile.getAttribute(webpOK ? 'data-full-webp' : 'data-full');
                lbImg.alt = tile.dataset.caption;
                if (!caption) return;
                caption.textContent = tile.dataset.caption;
                prev.disabled = !adjacent(-1);
                next.disabled = !adjacent(1);
            }

            function adjacent(direction) {
                var visible = tiles.filter(function (tile) { return !tile.hidden; });
                return visible[visible.indexOf(active) + direction];
            }

            function stepPhoto(direction) {
                var tile = adjacent(direction);
                if (tile) showPhoto(tile);
                if (document.activeElement.disabled) lbClose.focus();
            }

            if (prev && next) {
                prev.addEventListener('click', function () { stepPhoto(-1); });
                next.addEventListener('click', function () { stepPhoto(1); });
                lb.addEventListener('keydown', function (event) {
                    if (event.key === 'ArrowLeft') stepPhoto(-1);
                    if (event.key === 'ArrowRight') stepPhoto(1);
                });
            }

            function openLb(t) {
                opener = t;
                document.addEventListener('keydown', lbTrap, true);
                showPhoto(t);
                lb.classList.add('active');
                var main = document.querySelector('main');
                if (!main.contains(lb)) main.inert = true;
                lb.setAttribute('aria-hidden', 'false');
                document.body.style.overflow = 'hidden';
                lbClose.focus();
            }
            function closeLb() {
                document.removeEventListener('keydown', lbTrap, true);
                lb.classList.remove('active');
                document.querySelector('main').inert = false;
                lb.setAttribute('aria-hidden', 'true');
                lbImg.src = BLANK;
                document.body.style.overflow = '';
                if (opener) { opener.focus(); opener = null; }
            }
            document.querySelectorAll('.gallery-item').forEach(function (t) {
                t.addEventListener('click', function () { openLb(t); });
            });
            lbClose.addEventListener('click', closeLb);
            lb.addEventListener('click', function (e) {
                if (e.target === lb || e.target === lbImg) closeLb();
            });
            document.addEventListener('keydown', function (e) {
                if (e.key === 'Escape' && lb.classList.contains('active')) closeLb();
            });
        }

        document.addEventListener('keydown', function (e) {
            if (e.key === 'Escape' && menu.classList.contains('open')) closeMenu();
        });

        /* ---------- FAQ ---------- */
        document.querySelectorAll('.faq-item').forEach(function (item, i) {
            var q = item.querySelector('.faq-q'), a = item.querySelector('.faq-a');
            if (!q || !a) return;
            a.id = 'faq-a-' + i; q.id = 'faq-q-' + i;
            q.setAttribute('aria-controls', a.id);
            a.setAttribute('role', 'region');
            a.setAttribute('aria-labelledby', q.id);
            q.setAttribute('aria-expanded', 'false');
            a.hidden = true;
            q.addEventListener('click', function () {
                var open = q.getAttribute('aria-expanded') === 'true';
                q.setAttribute('aria-expanded', String(!open));
                a.hidden = open;
                item.classList.toggle('is-open', !open);
            });
        });

        /* ---------- splash: at least ~0.7s so it reads, then fade ---------- */
        (function () {
            var root = document.documentElement, s = document.querySelector('.splash');
            if (!s) return;
            if (root.className.indexOf('splash-on') < 0) { s.parentNode.removeChild(s); return; }
            var shown = performance.now() - (window.__hyS || 0);
            setTimeout(function () {
                root.className += ' splash-done';
                setTimeout(function () { if (s.parentNode) s.parentNode.removeChild(s); }, 350);
            }, Math.max(0, 700 - shown));
        })();

        /* ---------- auto reveals: cards, photos, headings below the fold ---------- */
        (function () {
            if (window.matchMedia('(prefers-reduced-motion: reduce)').matches || !window.IntersectionObserver) return;
            var fold = window.innerHeight;
            var picks = [].slice.call(document.querySelectorAll(
                'main .tile, main figure, main .faq-item, main .lift, main h2, main .post, main .feature'));
            var marked = [];
            picks.forEach(function (el) {
                if (el.closest('.reveal, .rv, dialog, [hidden]') || el.querySelector('.reveal')) return;
                if (el.getBoundingClientRect().top < fold) return;
                var sibs = el.parentNode ? [].filter.call(el.parentNode.children, function (c) {
                    return marked.indexOf(c) >= 0; }).length : 0;
                el.style.setProperty('--d', Math.min(sibs, 3) * 70 + 'ms');
                el.classList.add('rv');
                marked.push(el);
            });
            if (!marked.length) return;
            var io = new IntersectionObserver(function (entries) {
                entries.forEach(function (e) {
                    if (!e.isIntersecting) return;
                    e.target.classList.add('is-in');
                    io.unobserve(e.target);
                });
            }, { rootMargin: '0px 0px -6% 0px', threshold: .05 });
            marked.forEach(function (el) { io.observe(el); });
            setTimeout(function () {
                marked.forEach(function (el) { el.classList.add('is-in'); });
            }, 6000);
        })();

        /* ---------- scroll reveals ----------
           One fade per element, the first time it comes into view, then the
           observer lets it go. Opacity and transform only, so it stays on the
           compositor; anything above the fold is deliberately not marked. */
        var reveals = [].slice.call(document.querySelectorAll('.reveal'));
        if (reveals.length) {
            var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
            if (still || !window.IntersectionObserver) {
                reveals.forEach(function (el) { el.classList.add('is-in'); });
            } else {
                var io = new IntersectionObserver(function (entries) {
                    entries.forEach(function (e) {
                        if (!e.isIntersecting) return;
                        e.target.classList.add('is-in');
                        io.unobserve(e.target);
                    });
                }, { rootMargin: '0px 0px -8% 0px', threshold: .05 });
                reveals.forEach(function (el) { io.observe(el); });
                /* Nothing may stay invisible because the observer never fired.
                   A fast jump down the page, a script error further up, or a
                   render that never scrolls can all skip elements a reading
                   visitor would have triggered - and the failure mode is a
                   blank section, not a missing animation. After five seconds
                   everything shows regardless of where the reader is. */
                setTimeout(function () {
                    reveals.forEach(function (el) { el.classList.add('is-in'); });
                }, 5000);
            }
        }

    })();
    </script>
    <script src="/site-interactions.js" defer></script>
</body>
</html>
"""
