"""Builds the profile README SVGs (light + dark). Run: python gen.py"""
import base64
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent / "assets"
AVATAR = base64.b64encode((OUT / "avatar.jpg").read_bytes()).decode()

SANS = "Inter, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', Menlo, Consolas, monospace"

THEMES = {
    "light": dict(bg="#ffffff", border="#e4e4e7", text="#09090b", muted="#71717a",
                  faint="#a1a1aa", chip="#f4f4f5", bar="#fafafa", dot="#d4d4d8"),
    "dark": dict(bg="#0a0a0a", border="#27272a", text="#fafafa", muted="#a1a1aa",
                 faint="#52525b", chip="#18181b", bar="#111111", dot="#3f3f46"),
}

STYLE = """
  .f { opacity: 0; animation: up .6s cubic-bezier(.2,.8,.2,1) forwards; }
  @keyframes up { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: none; } }
  .pulse { transform-box: fill-box; transform-origin: center; animation: pulse 2.4s ease-out infinite; }
  @keyframes pulse { 0% { opacity: .6; transform: scale(1); } 100% { opacity: 0; transform: scale(2.6); } }
  @media (prefers-reduced-motion: reduce) { .f, .pulse { animation: none; opacity: 1; } .pulse { opacity: 0; } }
"""


def mono_w(s, size):
    return len(s) * size * 0.6


def hero(t):
    W, H = 860, 300
    chips = ["TypeScript", "React", "React Native", "Flutter", "Python", "C#", "Supabase"]
    x, chip_svg = 48, []
    for i, c in enumerate(chips):
        w = mono_w(c, 12) + 22
        chip_svg.append(
            f'<g class="f" style="animation-delay:{.45 + i*.05:.2f}s">'
            f'<rect x="{x}" y="236" width="{w:.0f}" height="26" rx="13" fill="{t["chip"]}" stroke="{t["border"]}"/>'
            f'<text x="{x + w/2:.0f}" y="253" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{t["muted"]}">{escape(c)}</text></g>')
        x += w + 8

    rows = [("role", "CS student, 3rd yr @ USC"), ("into", "mobile, web, dev tools"),
            ("since", "2023 on GitHub")]
    kv = []
    for i, (k, v) in enumerate(rows):
        y = 104 + i * 30
        kv.append(
            f'<g class="f" style="animation-delay:{.25 + i*.07:.2f}s">'
            f'<text x="560" y="{y}" font-family="{MONO}" font-size="12.5" fill="{t["faint"]}">{k}</text>'
            f'<text x="612" y="{y}" font-family="{MONO}" font-size="12.5" fill="{t["text"]}">{escape(v)}</text></g>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>{STYLE}</style>
<defs><clipPath id="av"><circle cx="92" cy="122" r="44"/></clipPath></defs>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{t["bg"]}" stroke="{t["border"]}"/>
<path d="M16.5 .5 H{W-16.5} A16 16 0 0 1 {W-.5} 16.5 V40.5 H.5 V16.5 A16 16 0 0 1 16.5 .5 Z" fill="{t["bar"]}"/>
<line x1=".5" y1="40.5" x2="{W-.5}" y2="40.5" stroke="{t["border"]}"/>
<circle cx="24" cy="20.5" r="5" fill="{t["dot"]}"/><circle cx="42" cy="20.5" r="5" fill="{t["dot"]}"/><circle cx="60" cy="20.5" r="5" fill="{t["dot"]}"/>
<rect x="{W/2-110}" y="9" width="220" height="23" rx="7" fill="{t["bg"]}" stroke="{t["border"]}"/>
<text x="{W/2}" y="24.5" text-anchor="middle" font-family="{MONO}" font-size="11.5" fill="{t["muted"]}">choonhows.github.io</text>

<g class="f"><circle cx="92" cy="122" r="45" fill="{t["border"]}"/>
<image href="data:image/jpeg;base64,{AVATAR}" x="48" y="78" width="88" height="88" clip-path="url(#av)"/></g>

<g class="f" style="animation-delay:.08s"><text x="164" y="114" font-family="{SANS}" font-size="30" font-weight="650" letter-spacing="-.6" fill="{t["text"]}">ChoonHow</text></g>
<g class="f" style="animation-delay:.14s"><text x="165" y="142" font-family="{SANS}" font-size="15" fill="{t["muted"]}">I build apps and the tools around them.</text></g>
<g class="f" style="animation-delay:.2s">
<rect x="164" y="158" width="134" height="24" rx="12" fill="{t["chip"]}" stroke="{t["border"]}"/>
<circle class="pulse" cx="179" cy="170" r="3.5" fill="#22c55e"/><circle cx="179" cy="170" r="3.5" fill="#22c55e"/>
<text x="190" y="174" font-family="{SANS}" font-size="12" fill="{t["text"]}">Building SukiMTG</text></g>

<line x1="536" y1="80" x2="536" y2="178" stroke="{t["border"]}"/>
{"".join(kv)}

<line x1="48" y1="212" x2="{W-48}" y2="212" stroke="{t["border"]}" stroke-dasharray="2 4"/>
{"".join(chip_svg)}
</svg>'''


PROJECTS = [
    ("sukimtg", "SukiMTG", ["Magic: The Gathering card prices", "and collection tracker for mobile."], "TypeScript", "#3178c6", "Expo"),
    ("caledoro", "Caledoro", ["Offline-first Pomodoro and task", "planner with Android widgets."], "Dart", "#00B4AB", "Flutter"),
    ("skills", "agent-skills-updater", ["Keeps vendored Claude Code / Codex", "skills synced with upstream."], "Python", "#3572A5", "CLI"),
    ("portfolio", "choonhows.github.io", ["My portfolio. Where the rest", "of the work lives."], "TypeScript", "#3178c6", "React"),
]


def card(t, name, desc, lang, color, tag, delay):
    W, H = 420, 136
    lines = "".join(
        f'<text x="24" y="{66 + i*20}" font-family="{SANS}" font-size="13.5" fill="{t["muted"]}">{escape(l)}</text>'
        for i, l in enumerate(desc))
    tw = mono_w(tag, 11) + 16
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>{STYLE}</style>
<g class="f" style="animation-delay:{delay}s">
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="{t["bg"]}" stroke="{t["border"]}"/>
<text x="24" y="38" font-family="{SANS}" font-size="16.5" font-weight="600" letter-spacing="-.2" fill="{t["text"]}">{escape(name)}</text>
<path d="M{W-38} 28 L{W-28} 18 M{W-36} 18 H{W-28} V26" stroke="{t["faint"]}" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
{lines}
<circle cx="29" cy="{H-22}" r="5" fill="{color}"/>
<text x="41" y="{H-18}" font-family="{SANS}" font-size="12.5" fill="{t["muted"]}">{lang}</text>
<rect x="{W-24-tw:.0f}" y="{H-33}" width="{tw:.0f}" height="20" rx="10" fill="{t["chip"]}" stroke="{t["border"]}"/>
<text x="{W-24-tw/2:.0f}" y="{H-19}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{t["muted"]}">{tag}</text>
</g></svg>'''


for mode, t in THEMES.items():
    (OUT / f"hero-{mode}.svg").write_text(hero(t), encoding="utf-8")
    for i, (slug, *rest) in enumerate(PROJECTS):
        (OUT / f"{slug}-{mode}.svg").write_text(card(t, *rest, delay=.1 + i * .08), encoding="utf-8")
print("ok")
