#!/usr/bin/env python3
"""Markhor desktop website builder. Plain HTML out, in the repo root
(so GitHub Pages can serve the branch root directly). No server, no JS framework.
Run: python3 build.py && ./node_modules/.bin/tailwindcss -i src/input.css -o assets/site.css --minify
(or: npm run build)"""
import pathlib, re
R = pathlib.Path(__file__).parent
GH = "https://github.com/mahtab2003/Markhor"
REL = GH + "/releases"
SHA = "92d43fcc4d111d862dc341fec3aa88afcccd62d66d9dbc5e21339889efe20fa9"  # markhor_0.1.1_amd64.deb, computed locally 2026-12-17
SIZE = "25,029,046 bytes (23.9 MiB)"

MANUAL = "assets/markhor-manual.pdf"  # 43 pages, 2.2 MB, Markhor 0.1
LEGAL = '<div class="not-prose mt-6 rounded-widget border border-mborder bg-msurface p-6 text-sm leading-relaxed shadow-card dark:border-dborder dark:bg-dsurface"><p class="font-bold">No warranty. No liability.</p><p class="mt-3"><strong>Markhor is a hobby project</strong>, developed with AI-assisted coding under human\ndirection by Mahtab Hassan (NXTSDEV). <strong>Errors and issues are expected.</strong> It is a first\nrelease, not a stable or commercially supported product, and no support, maintenance or fitness for\nany particular purpose is promised.</p>\n<p class="mt-3">Markhor, this manual and the Markhor website are provided <strong>“AS IS”, without warranty of any\nkind, express or implied</strong> — including, but not limited to, any implied warranties of\nmerchantability, fitness for a particular purpose, title or non-infringement. The entire risk as to\nthe quality and performance of the software is with you.</p>\n<p class="mt-3"><strong>NXTSDEV, Mahtab Hassan and the contributors retain no liability whatsoever for damages of\nany sort arising from the use, installation, inability to use, or misuse of Markhor</strong> — including\ndata loss or corruption, system or hardware damage, loss of profits or any other financial loss,\nbusiness interruption, loss of goodwill, and any indirect, incidental, special, exemplary or\nconsequential damages — <strong>even if advised of the possibility of such damages</strong>. If the\nsoftware proves defective, you assume the entire cost of any servicing, repair or correction.</p>\n<p class="mt-3"><strong>Use it entirely at your own risk. Back up your data before installing</strong>, keep your\nexisting desktop session installed, and try Markhor in a virtual machine or a second session first if\nthe machine matters to you.</p>\n<p class="mt-3">This notice is aligned with <strong>sections 15 (Disclaimer of Warranty) and 16 (Limitation of\nLiability) of the GNU General Public License, version 3</strong>, under which Markhor is licensed\n(GPL-3.0-or-later). The full licence text is in the repository. Where applicable law does not allow a\nlimitation of liability in full, liability is limited to the greatest extent that law permits.</p></div>'
MANUAL_BLURB = """<h2>The complete manual (PDF)</h2>
<p>One document, five books: <strong>Getting Started Guide, Instruction Manual and Guide, Operating Instructions, Reference Manual</strong> (every configuration file, all 220 metric tokens, <code>markhorctl</code>) and <strong>Service and Repair Manual</strong> — plus the licence and the no-liability terms. 43 pages, A4, for Markhor 0.1.</p>
<p><a href="assets/markhor-manual.pdf"><strong>Download markhor-manual.pdf</strong></a> (2.2 MB). Read the notice on page 3 before installing.</p>"""

def icon(name, cls="h-5 w-5"):
    s = (R/"assets/icons"/f"{name}.svg").read_text()
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S).strip()
    s = s.replace('width="24" height="24"', f'class="{cls}" aria-hidden="true"')
    return s

NAV = [("Preview","preview.html"),("Downloads","downloads.html"),("Releases","releases.html"),
       ("Guides","guides.html"),("Blog","blog.html"),("FAQ","faq.html"),("Donate","donate.html")]
FOOT = [("Desktop",[("Preview","preview.html"),("Downloads","downloads.html"),("Releases","releases.html"),("Archives","archives.html")]),
 ("Learn",[("Guides","guides.html"),("Install guide","guide-install.html"),("Customisation","guide-customisation.html"),("Development","guide-development.html")]),
 ("Project",[("Blog","blog.html"),("Contributing","contributing.html"),("Donate","donate.html"),("FAQ","faq.html")]),
 ("About",[("NXTSDEV","about.html"),("Licence and credits","licence.html"),("GitHub",GH),("Issues",GH+"/issues")])]

def page(slug, title, desc, body):
    base = '<base href="/markhor-website/">' if slug == "404.html" else ""  # Pages serves 404 at any depth
    nav = "".join(f'<a class="rounded-full px-3 py-1.5 text-sm font-medium hover:bg-black/5 dark:hover:bg-white/10 {"text-maccent dark:text-daccent" if u==slug else ""}" href="{u}">{t}</a>' for t,u in NAV)
    mnav = "".join(f'<a class="block rounded-card px-4 py-3 font-medium hover:bg-black/5 dark:hover:bg-white/10" href="{u}">{t}</a>' for t,u in NAV+[("Archives","archives.html"),("Contributing","contributing.html"),("About","about.html"),("GitHub",GH)])
    foot = "".join(f'<nav aria-label="{h}"><h2 class="text-sm font-semibold">{h}</h2><ul class="mt-3 space-y-2 text-sm text-msub dark:text-dsub">' +
        "".join(f'<li><a class="hover:underline" href="{u}">{t}</a></li>' for t,u in ls) + "</ul></nav>" for h,ls in FOOT)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
{base}<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Markhor</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Markhor">
<meta property="og:title" content="{title} — Markhor"><meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/logo/markhor-circle-512.png">
<meta name="twitter:card" content="summary">
<link rel="icon" href="assets/logo/markhor-circle.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/site.css">
<script>try{{var t=localStorage.getItem('markhor-theme');if(t==='dark'||(!t&&matchMedia('(prefers-color-scheme: dark)').matches))document.documentElement.classList.add('dark')}}catch(e){{}}</script>
</head>
<body class="bg-mbg text-mtext antialiased dark:bg-dbg dark:text-dtext">
<a href="#main" class="sr-only focus:not-sr-only focus:absolute focus:z-50 focus:bg-msurface focus:p-3 dark:focus:bg-dsurface">Skip to content</a>
<header class="glass sticky top-0 z-40 border-b border-mborder/70 dark:border-dborder/70">
<div class="mx-auto flex h-14 max-w-6xl items-center gap-2 px-4 sm:px-6">
<a href="index.html" class="flex shrink-0 items-center gap-2.5 font-bold tracking-tight">
<img src="assets/logo/markhor-circle.svg" alt="" class="h-8 w-8 dark:hidden"><img src="assets/logo/markhor-circle-white.svg" alt="" class="hidden h-8 w-8 dark:block">
<span>Markhor</span><span class="hidden rounded-full bg-black/5 px-2 py-0.5 text-xs font-semibold text-msub dark:bg-white/10 dark:text-dsub sm:inline">0.1.1</span></a>
<nav class="ml-auto hidden items-center lg:flex" aria-label="Main">{nav}
<a class="ml-2 rounded-full bg-maccent px-4 py-1.5 text-sm font-semibold text-white hover:brightness-110 dark:bg-daccent" href="{GH}">GitHub</a></nav>
<div class="ml-auto flex items-center gap-1 lg:ml-2">
<button id="theme" type="button" aria-label="Toggle light or dark theme" class="rounded-full p-2 hover:bg-black/5 dark:hover:bg-white/10"><span class="dark:hidden">{icon('moon')}</span><span class="hidden dark:inline">{icon('sun')}</span></button>
<button id="menu" type="button" aria-label="Open menu" aria-expanded="false" class="rounded-full p-2 hover:bg-black/5 dark:hover:bg-white/10 lg:hidden"><svg class="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
</div></div>
<nav id="mnav" class="hidden border-t border-mborder/70 px-4 py-3 dark:border-dborder/70 lg:hidden" aria-label="Mobile">{mnav}</nav>
</header>
<main id="main">{body}</main>
<footer class="border-t border-mborder dark:border-dborder">
<div class="mx-auto grid max-w-6xl gap-10 px-4 py-12 sm:grid-cols-2 sm:px-6 lg:grid-cols-5">
<div><div class="flex items-center gap-2.5 font-bold"><img src="assets/logo/markhor-circle.svg" alt="" class="h-8 w-8 dark:hidden"><img src="assets/logo/markhor-circle-white.svg" alt="" class="hidden h-8 w-8 dark:block">Markhor</div>
<p class="mt-3 text-sm leading-relaxed text-msub dark:text-dsub">A macOS-inspired desktop environment for Linux (X11), written in Rust. By NXTSDEV.</p></div>
{foot}</div>
<div class="mx-auto max-w-6xl space-y-2 border-t border-mborder px-4 py-6 text-xs leading-relaxed text-msub dark:border-dborder dark:text-dsub sm:px-6">
<p>Markhor is free software under the GPL-3.0-or-later. This website is GPL-3.0. UI icons: Lucide (ISC). See <a class="underline" href="licence.html">licence and credits</a>.</p>
<p><strong>No warranty, no liability.</strong> Markhor is a hobby project, provided “AS IS” without warranty of any kind. NXTSDEV, Mahtab Hassan and the contributors retain no liability for any damages of any sort — including data loss, system or hardware damage and financial loss — even if advised of the possibility. Use it entirely at your own risk and back up your data first. <a class="underline" href="licence.html">Full notice</a> · <a class="underline" href="assets/markhor-manual.pdf">Manual (PDF)</a></p>
<p>Markhor is an independent open-source project by NXTSDEV. It is not affiliated with, endorsed by, or sponsored by Apple Inc. macOS is a trademark of Apple Inc., mentioned only to describe what inspired the design. Markhor contains no Apple code, artwork, fonts or assets.</p>
</div></footer>
<script>
document.getElementById('theme').onclick=function(){{var d=document.documentElement.classList.toggle('dark');try{{localStorage.setItem('markhor-theme',d?'dark':'light')}}catch(e){{}}}};
var m=document.getElementById('menu'),n=document.getElementById('mnav');
m.onclick=function(){{var o=n.classList.toggle('hidden');m.setAttribute('aria-expanded',String(!o))}};
</script>
</body></html>
"""
    (R/slug).write_text(html); print(slug)

def wrap(c, cls="max-w-3xl"): return f'<div class="prose-m mx-auto {cls} px-4 py-12 sm:px-6 sm:py-16">{c}</div>'
def h1(t, sub=""):
    return f'<h1 class="text-4xl font-bold tracking-tight sm:text-5xl">{t}</h1>' + (f'<p class="mt-4 text-lg leading-relaxed text-msub dark:text-dsub">{sub}</p>' if sub else "")
def shot(src, alt, cap=""):
    return (f'<figure class="overflow-hidden rounded-card border border-mborder bg-msurface shadow-window dark:border-dborder dark:bg-dsurface">'
      f'<div class="flex items-center gap-2 border-b border-mborder px-3.5 py-2.5 dark:border-dborder" aria-hidden="true">'
      f'<span class="h-3 w-3 rounded-full bg-close"></span><span class="h-3 w-3 rounded-full bg-min"></span><span class="h-3 w-3 rounded-full bg-max"></span></div>'
      f'<a href="assets/screenshots/{src}"><img src="assets/screenshots/{src}" alt="{alt}" loading="lazy" class="w-full"></a>'
      + (f'<figcaption class="px-4 py-3 text-sm text-msub dark:text-dsub">{cap}</figcaption>' if cap else "") + "</figure>")
def card(ic, t, d, href=""):
    inner = f'<div class="mb-3 inline-flex rounded-xl2 bg-maccent/10 p-2.5 text-maccent dark:bg-daccent/15 dark:text-daccent">{icon(ic,"h-6 w-6")}</div><h3 class="font-semibold">{t}</h3><p class="mt-1.5 text-sm leading-relaxed text-msub dark:text-dsub">{d}</p>'
    cls = "block rounded-widget border border-mborder bg-msurface p-5 shadow-card dark:border-dborder dark:bg-dsurface"
    return f'<a class="{cls} transition hover:-translate-y-0.5" href="{href}">{inner}</a>' if href else f'<div class="{cls}">{inner}</div>'
BTN = "inline-flex items-center gap-2 rounded-full bg-maccent px-6 py-3 font-semibold text-white shadow-card transition hover:brightness-110 dark:bg-daccent"
BTN2 = "glass inline-flex items-center gap-2 rounded-full border border-mborder px-6 py-3 font-semibold shadow-card dark:border-dborder"

FEATURES = [
 ("folder","Minder","The file manager: tabs, icon, list, column and gallery views, tags, smart folders, Quick Peek, Trash, drag and drop."),
 ("search","Moonlight","Search apps, files, notes and contacts, with a calculator and unit conversion built in."),
 ("layout-grid","Markpad and Mission Deck","A full-screen app grid with search, and every window as a live thumbnail — with Places (workspaces) and Hot Edges."),
 ("sliders-horizontal","Control Hub and Notice Center","Honest status controls that only appear when the hardware exists, plus notifications from the clock."),
 ("settings","System Settings, no dead toggles","Real controls only. Multi-value fields open a preview modal with Apply and Cancel; Cancel writes nothing."),
 ("palette","Everything is a token","Every size, colour, radius, duration and spacing value lives in live-reloaded TOML — no hard-coded numbers, no restart."),
 ("lock","A login screen you can restructure","Real PAM lock screen: box position, card or minimal, clock, wallpaper, greeting, accent and power buttons, with live preview."),
 ("zap","Its own window manager","Traffic-light titlebars, tiling, the Magic Lamp minimise, per-Place wallpapers, and a clean compositor-off path for remote sessions."),
 ("shield","Never runs the GUI as root","The Markhor Store is apt/PackageKit-backed; privileged work goes through polkit, in Markhor's own authentication sheet."),
]
APPS = "Notes, Calendar, Reminders, Photos, Music, Player, Podcasts, Voice Notes, Contacts, Maps, Clock, Weather, Calculator, Preview, Screenshot, Fonts, Sticky Notes, Widgets and the Markhor Store"

# ---------- Home ----------
home = f"""
<section class="relative overflow-hidden">
<img src="assets/aurora-light.png" alt="" class="absolute inset-0 h-full w-full object-cover dark:hidden">
<img src="assets/aurora-dark.png" alt="" class="absolute inset-0 hidden h-full w-full object-cover dark:block">
<div class="absolute inset-0 bg-gradient-to-b from-white/30 via-transparent to-mbg dark:from-black/20 dark:to-dbg"></div>
<div class="relative mx-auto max-w-6xl px-4 pb-14 pt-16 text-center sm:px-6 sm:pt-24">
<img src="assets/logo/markhor-circle.svg" alt="Markhor logo — a leaping markhor in a circle" class="mx-auto h-28 w-28 drop-shadow-lg dark:hidden sm:h-36 sm:w-36">
<img src="assets/logo/markhor-circle-white.svg" alt="Markhor logo — a leaping markhor in a circle" class="mx-auto hidden h-28 w-28 drop-shadow-lg dark:block sm:h-36 sm:w-36">
<p class="glass mx-auto mt-6 w-fit rounded-full border border-mborder px-3.5 py-1 text-xs font-semibold dark:border-dborder sm:text-sm">Markhor 0.1.1 · fresh-install fixes · 17 December 2026</p>
<h1 class="mx-auto mt-5 max-w-3xl text-4xl font-bold leading-[1.05] tracking-tight sm:text-6xl">A familiar desktop,<br>built from scratch in Rust.</h1>
<p class="mx-auto mt-5 max-w-2xl text-lg leading-relaxed text-mtext/80 dark:text-dtext/85">Markhor is a macOS-inspired desktop environment for Linux (X11): its own window manager and compositor, menu bar, Dock and first-party apps — with every visual value in live-reloaded tokens you can change.</p>
<div class="mt-8 flex flex-wrap justify-center gap-3">
<a class="{BTN}" href="downloads.html">Download 0.1.1</a><a class="{BTN2}" href="preview.html">See it first</a></div>
<p class="mt-4 text-sm text-mtext/75 dark:text-dtext/80">Free software, GPL-3.0-or-later · Debian / Ubuntu .deb · X11 · a hobby project, so expect rough edges</p>
<div class="mx-auto mt-12 max-w-4xl text-left">{shot("desktop-light.png","Markhor 0.1 desktop in light mode: menu bar, aurora wallpaper, clock and calendar widgets, floating Dock")}</div>
</div></section>
<section class="mx-auto max-w-6xl px-4 py-14 sm:px-6">
<h2 class="text-3xl font-bold tracking-tight">Its own names, its own code</h2>
<p class="mt-3 max-w-2xl leading-relaxed text-msub dark:text-dsub">Close enough to feel familiar, ours enough to be honest. No Apple code, artwork, fonts or assets — Markhor is named for the spiral-horned wild goat of the Hindu Kush, the national animal of Pakistan.</p>
<div class="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">{''.join(card(*f) for f in FEATURES)}</div>
</section>
<section class="mx-auto max-w-6xl px-4 pb-14 sm:px-6"><div class="grid items-center gap-8 lg:grid-cols-2">
<div><h2 class="text-3xl font-bold tracking-tight">A Dock that floats over your work</h2>
<p class="mt-3 leading-relaxed text-msub dark:text-dsub">Pinned and running apps, magnification, drag to resize, auto-hide, Trash — and by default a floating overlay, so a maximised app uses the whole screen instead of stopping above a reserved band. Reserved space is one toggle away if you prefer it.</p>
<p class="mt-3 leading-relaxed text-msub dark:text-dsub">First-party apps included: {APPS}.</p>
<a class="mt-5 inline-flex items-center gap-1 font-semibold text-maccent dark:text-daccent" href="guide-customisation.html">Make it yours {icon('chevron-right','h-4 w-4')}</a></div>
{shot("dock-overlay.png","Markhor Dock floating over a maximised window in dark mode, compositor off","Real proof screenshot, dark, compositor off — the remote-session path.")}
</div></section>
<section class="mx-auto max-w-6xl px-4 pb-16 sm:px-6">
<div class="rounded-widget border border-mborder bg-msurface p-6 shadow-card dark:border-dborder dark:bg-dsurface sm:p-10">
<h2 class="text-2xl font-bold tracking-tight">Read this before you install</h2>
<p class="mt-3 max-w-3xl leading-relaxed text-msub dark:text-dsub">This project was started as a <strong class="text-mtext dark:text-dtext">hobby</strong>, so errors and issues are expected. It is built with <strong class="text-mtext dark:text-dtext">AI-assisted coding, human-directed by Mahtab (NXTSDEV)</strong> — the design decisions, testing and final say are human; a lot of the code is written with AI assistance, then built, tested and proof-gated. 0.1 was the first tagged release and 0.1.1 is a same-day fix release, not a stable one. Keep your previous session installed, or try it in a VM first.</p>
<div class="mt-6 flex flex-wrap gap-3"><a class="{BTN}" href="guide-install.html">Install guide</a><a class="{BTN2}" href="faq.html">Honest FAQ</a></div>
</div></section>"""
page("index.html","Markhor desktop","Markhor 0.1.1 — a macOS-inspired desktop environment for Linux (X11), written in Rust. Free software, GPL-3.0-or-later, by NXTSDEV.",home)

# ---------- Preview ----------
SHOTS = [
 ("desktop-light.png","Markhor desktop, light mode","Desktop, light — menu bar, widgets, floating Dock. 0.1."),
 ("desktop-dark-comp-off.png","Markhor desktop, dark mode with compositor off","Desktop, dark, compositor off — as in a remote session. 0.1."),
 ("about-light.png","Settings About page showing Markhor 0.1, light","Settings, About. 0.1."),
 ("about-dark.png","Settings About page, dark","Settings, About, dark. 0.1."),
 ("settings-moonlight.png","Moonlight settings in System Settings","System Settings — Moonlight. 0.1."),
 ("start-menu.png","The Markhor menu open from the menu bar","The Markhor menu. 0.1."),
 ("lock-dark.png","Markhor lock screen, dark","Lock screen, dark. 0.1."),
 ("lock-minimal.png","Minimal left-aligned lock screen layout","Lock screen, minimal layout — same screen, different tokens."),
 ("login-settings.png","Login Screen settings with live preview","Settings, Login Screen, with live preview."),
 ("dock-overlay.png","Dock floating over a maximised window","Dock overlay over a maximised app, dark, compositor off."),
]
page("preview.html","Preview","Real scripted proof screenshots of Markhor 0.1 — desktop, Settings, Dock and lock screen, light and dark.",
 f'<div class="mx-auto max-w-6xl px-4 py-12 sm:px-6 sm:py-16">{h1("Preview","Scripted proof screenshots of the real session, not mock-ups. Click any image for the full size. Compositor-off shots are included on purpose: remote sessions are a first-class path.")}'
 f'<div class="mt-10 grid gap-6 md:grid-cols-2">{"".join(shot(*s) for s in SHOTS)}</div></div>')

# ---------- Downloads ----------
page("downloads.html","Downloads","Download Markhor 0.1.1 for Debian and Ubuntu (.deb, amd64), verify the SHA-256, and read the honest requirements.",
 wrap(h1("Downloads","Markhor 0.1.1, 17 December 2026 — fresh-install fixes for the first tagged release. Use this version, not 0.1.")+f"""
<div class="not-prose mt-8 rounded-widget border border-mborder bg-msurface p-6 shadow-card dark:border-dborder dark:bg-dsurface">
<div class="flex flex-wrap items-center gap-4"><img src="assets/logo/markhor-circle.svg" alt="" class="h-14 w-14 dark:hidden"><img src="assets/logo/markhor-circle-white.svg" alt="" class="hidden h-14 w-14 dark:block">
<div class="min-w-0"><p class="text-xl font-bold">Markhor 0.1.1</p><p class="text-sm text-msub dark:text-dsub">Debian / Ubuntu · amd64 · X11 session</p></div>
<a class="{BTN} w-full justify-center sm:ml-auto sm:w-auto" href="{REL}">Check GitHub Releases</a></div>
<dl class="mt-6 space-y-3 text-sm">
<div><dt class="font-semibold">Package</dt><dd class="text-msub dark:text-dsub"><code>markhor_0.1.1_amd64.deb</code> — {SIZE}</dd></div>
<div><dt class="font-semibold">SHA-256</dt><dd class="break-all font-mono text-xs leading-relaxed text-msub dark:text-dsub">{SHA}</dd></div>
</dl><p class="mt-4 text-sm text-msub dark:text-dsub"><strong>Asset upload still pending:</strong> the <code>v0.1.1</code> tag is public on GitHub, but when this page was updated on 17 December 2026 no GitHub Release with the .deb attached had been published yet, so there is no direct package link to give you here. Check the releases page above; when the asset appears, the checksum printed here is the one it must match. If the checksum you compute differs from the one above, do not install it. Until then, you can build from source from the public <code>v0.1.1</code> tag.</p></div>
<h2>Why not 0.1?</h2>
<p>Plainly: the 0.1 .deb had a dependency (<code>Depends</code>) bug that made it not installable on Ubuntu, and on a fresh install the Dock could show black corners and the desktop widgets could stay hidden. 0.1.1 fixes those fresh-install problems (and a wrapping chip on the Settings About page). If you have a 0.1 package, do not install it — use 0.1.1.</p>
<h2>Install</h2>
<pre><code>sha256sum markhor_0.1.1_amd64.deb   # must match the SHA-256 above
sudo apt install ./markhor_0.1.1_amd64.deb</code></pre>
<p><code>apt install ./…</code> pulls the dependencies (fonts-inter, libpam, cairo/pango, librsvg2-bin, x11-xserver-utils) for you; plain <code>dpkg -i</code> does not. Then log out and pick <strong>Markhor</strong> in your display manager's session menu. Your existing desktop stays installed and selectable. From a TTY, <code>markhor</code> starts the supervisor.</p>
<p>To remove it: <code>sudo apt remove markhor</code> — your <code>~/.config/markhor</code> is left alone.</p>
<h2>Requirements, honestly</h2>
<ul><li><strong>X11 only.</strong> Markhor does not replace a Wayland compositor, and there is no Wayland session.</li>
<li>Debian or Ubuntu for the .deb, amd64. Tested mainly there, including compositor-off remote (RDP/Xvfb) sessions. Other distros, HiDPI mixes and multi-GPU setups will find bugs.</li>
<li>A display manager (for example LightDM). Markhor ships no greeter of its own yet, so the screen before you log in still belongs to your display manager; the customisable login screen is Markhor's PAM lock screen.</li>
<li>Patience. 0.1.1 is a same-day fix release for a hobby project. Keep your previous session installed.</li></ul>
<h2>Other architectures, or from source</h2>
<p>The .deb is amd64. On another architecture, or if you would rather see what you are running, <a href="guide-development.html">build it from source</a> — branch <code>dev</code> at <a href="{GH}">github.com/mahtab2003/Markhor</a>.</p>
<p>Older development builds are described in <a href="archives.html">Archives</a>; they were never published as releases, so there is nothing to download there.</p>
{MANUAL_BLURB}
<h2>Before you install: no warranty, no liability</h2>
{LEGAL}"""))

# ---------- Releases / Archives ----------
page("releases.html","Releases","Markhor releases: 0.1.1 fixes the 0.1 fresh-install bugs; 0.1 was the first tagged release. Versioning continues 0.1, 0.1.1, 0.2.",
 wrap(h1("Releases","Versioning runs upward from 0.1: 0.1, 0.1.1, 0.2, and so on. The long 0.0.x series before it is development history.")+f"""
<h2>Markhor 0.1.1 — 17 December 2026</h2>
<p>A same-day fix release for problems a fresh install exposed. <strong>Use 0.1.1, not 0.1.</strong></p>
<ul><li><strong>Packaging:</strong> the 0.1 .deb had a dependency (<code>Depends</code>) bug — it named <code>libgobject-2.0-0</code>, which Ubuntu does not ship under that name — that made it not installable on Ubuntu. Fixed.</li>
<li><strong>Black Dock corners</strong> on compositor-off surfaces (depth-24, as on older Xorg and in remote sessions). Fixed.</li>
<li><strong>Hidden desktop widgets:</strong> widgets now sit above the desktop as they should. Fixed.</li>
<li>A wrapping chip on the Settings About page. Fixed.</li></ul>
<p>Package: <code>markhor_0.1.1_amd64.deb</code>, {SIZE}, SHA-256 <code>{SHA}</code>. The <code>v0.1.1</code> tag is public; when this page was updated on 17 December 2026 the GitHub Release asset upload was still pending, so check the <a href="{REL}">releases page</a> rather than trusting any direct link. The known issues listed under 0.1 below otherwise still apply, and the 43-page manual is still the 0.1 manual.</p>
<p><a href="downloads.html">Download 0.1.1</a> · <a href="{REL}">GitHub releases</a></p>
<h2>Markhor 0.1 — 17 December 2026</h2>
<p>The first tagged release, and the first under the Markhor name. A complete, token-driven desktop: framing window manager with its own compositor, menu bar, Dock, Minder, Moonlight, Markpad, Mission Deck, Control Hub, Notice Center, System Settings with real controls only, a customisable PAM login/lock screen, the Markhor Store, and first-party apps ({APPS}).</p>
<p>Usable and heavily proof-tested — hundreds of unit tests plus scripted screenshot and interaction gates you can run yourself — but a first release, not a stable one.</p>
<h3>Known issues in 0.1 (still true in 0.1.1, apart from the fixes above)</h3>
<ul><li>No display-manager greeter of its own. Opt-in styling files ship in <code>/usr/share/markhor/greeter</code> (never auto-applied, not yet tested against a live LightDM/xrdp).</li>
<li>X11 only. No Wayland session.</li>
<li>No Secret Service of its own yet; GTK3 built-in choosers, Qt apps and ScreenCast get theme/portal integration, not a fully Markhor-drawn surface.</li>
<li>Wallpaper Span and per-display wallpapers are deferred; login wallpaper slideshow and entrance animations too.</li>
<li>Some hardware paths (brightness, Bluetooth, battery, printers, polkit correct-password on every setup) are probe-, fixture- or simulation-proved rather than proved on a wide range of real machines.</li>
<li>Tested mainly on Debian/Ubuntu. Other setups will find bugs — please report them.</li></ul>
<p><a href="downloads.html">Download 0.1.1 instead</a> · <a href="{REL}">GitHub releases</a> · <a href="blog-markhor-0-1.html">Release post</a></p>
<h2>What comes next</h2>
<p>Fixes from real use first. There is no published date for 0.2, and this page will not invent one.</p>"""))

page("archives.html","Archives","The 0.0.x development history behind Markhor 0.1 — recorded version by version, known limits included.",
 wrap(h1("Archives","Before 0.1 there was a long 0.0.x series. It is history, not a download shelf.")+f"""
<p>Markhor was developed in the open in small, numbered steps: well over two hundred 0.0.x development versions, each with its own entry — what changed, which proofs ran, and what was still broken — in <code>STATUS.md</code> in the repository. The project also carried an earlier working name before it became Markhor; configuration and data from those builds are copied across automatically on first start, and the old directories are left untouched.</p>
<h2>Why there are no download links here</h2>
<p>The 0.0.x packages were local test builds. They were never published as releases, several are known to contain bugs that later versions fix, and offering them now would only waste your time. This page will not fake links for builds that were never released.</p>
<h2>Reading the history</h2>
<ul><li><a href="{GH}/blob/dev/STATUS.md">STATUS.md</a> — the version-by-version record, known limits included.</li>
<li><a href="{GH}/tree/dev/docs/screenshots">docs/screenshots</a> — proof screenshots per version, so you can watch the desktop change.</li>
<li><a href="{GH}/tree/dev/scripts">scripts/</a> — the screenshot and interaction gates each version had to pass.</li></ul>
<p>When a future release is superseded, it will be listed here with its real release link and checksum.</p>"""))

# ---------- Blog ----------
page("blog.html","Blog","Notes from Markhor development, by NXTSDEV.",
 f'<div class="mx-auto max-w-3xl px-4 py-12 sm:px-6 sm:py-16">{h1("Blog","Written when there is something real to say.")}'
 f'<div class="mt-10"><a class="block overflow-hidden rounded-widget border border-mborder bg-msurface shadow-card transition hover:-translate-y-0.5 dark:border-dborder dark:bg-dsurface" href="blog-markhor-0-1.html">'
 f'<img src="assets/screenshots/desktop-light.png" alt="Markhor 0.1 desktop in light mode" class="w-full">'
 f'<div class="p-6"><p class="text-sm font-semibold text-msub dark:text-dsub">17 December 2026 · Release</p>'
 f'<h2 class="mt-1 text-2xl font-bold tracking-tight">Markhor 0.1</h2>'
 f'<p class="mt-2 leading-relaxed text-msub dark:text-dsub">The first tagged release of a hobby desktop: what it is, how it was made, what is still broken, and why that is stated on the front page.</p></div></a></div></div>')

page("blog-markhor-0-1.html","Markhor 0.1","Markhor 0.1 is out: a macOS-inspired Rust desktop for Linux (X11), a hobby project built with AI-assisted coding, human-directed.",
 wrap('<p class="text-sm font-semibold text-msub dark:text-dsub">17 December 2026 · Mahtab, NXTSDEV</p><div class="mt-2">'+h1("Markhor 0.1")+"</div>"+f"""
<p>Markhor 0.1 is the first tagged release. It is a macOS-inspired desktop environment for Linux, X11, written in Rust: its own framing window manager and compositor, a menu bar, a Dock that floats over maximised apps, Minder for files, Moonlight for search, Markpad, Mission Deck with Places and Hot Edges, Control Hub, Notice Center, System Settings, a login screen you can restructure, and a full set of first-party apps.</p>
<p>The name is the markhor, the spiral-horned wild goat of the Hindu Kush and the national animal of Pakistan. The feature names are ours too. Familiar is the point; pretending to be something else is not.</p>
<h2>How it was made, plainly</h2>
<p>This started as a hobby, and it is built using AI-assisted coding, human-directed by me. The design decisions, the testing, the screenshots that get sent back with "fix the spacing", and the final say are human. A lot of the code is written with AI assistance, then built, tested and proof-gated before it ships.</p>
<p>That is on the front page rather than in a footnote, because you should know what you are running. In practice it means the test suite and the scripted proofs are real and you can run them yourself, the known limits are written down instead of papered over, and there will still be bugs the proofs did not catch — especially on hardware and distros it has not been tried on.</p>
<h2>The rules it was built under</h2>
<ul><li><strong>Tokens, not numbers.</strong> Every size, colour, radius, duration and spacing value lives in live-reloaded TOML.</li>
<li><strong>No dead toggles.</strong> A control that changes nothing is a release blocker. If hardware is absent, the tile says so.</li>
<li><strong>One balanced spacing system.</strong> Elements never touch borders — at default text, large text, and narrow windows.</li>
<li><strong>Proofs are the definition of done.</strong> Scripted screenshot and interaction gates, and a human looking at the screenshots.</li>
<li><strong>Remote sessions count.</strong> Compositor-off is a first-class path, not an afterthought.</li></ul>
<h2>What is still broken</h2>
<p>No greeter of its own, X11 only, no Secret Service yet, wallpaper Span deferred, and some hardware paths proved by probe or fixture rather than on many real machines. The full list is on the <a href="releases.html">releases page</a>. If you need a desktop that never surprises you, use a mature one and try Markhor in a VM or a second session first.</p>
<h2>Try it</h2>
<p><strong>Update, same day:</strong> 0.1.1 fixes a packaging bug that made the 0.1 .deb not installable on Ubuntu, plus black Dock corners and hidden widgets on a fresh install — use 0.1.1. <a href="downloads.html">Download 0.1.1</a>, verify the checksum, and keep your previous session installed. Issues are welcome, and so are fixes — finding a bug and reporting it clearly is a real contribution.</p>"""))

# ---------- Guides ----------
guides = [("file-text","The complete manual (PDF)","Getting started, instruction, operating, reference, and service and repair — one 43-page A4 PDF, no-liability notice included.","assets/markhor-manual.pdf"),
 ("zap","Install Markhor","The .deb, the checksum, picking the session, removing it cleanly.","guide-install.html"),
 ("palette","Customisation","Tokens, presets, the Theme Editor, Dock and login screen — live, no restart.","guide-customisation.html"),
 ("cpu","Development","Build from source, crate layout, IPC, plugins, and the proof gates.","guide-development.html"),
 ("users","Contributing","Issues, pull requests to dev, and the house rules that exist because breaking them shipped bugs.","contributing.html")]
page("guides.html","Guides","Install, customise, build and contribute to Markhor.",
 f'<div class="mx-auto max-w-6xl px-4 py-12 sm:px-6 sm:py-16">{h1("Guides","Short versions here; the full guides live in the repository and are linked from each page.")}'
 f'<div class="mt-10 grid gap-4 sm:grid-cols-2">{"".join(card(*g) for g in guides)}</div></div>')

page("guide-install.html","Install guide","Install Markhor 0.1.1 on Debian or Ubuntu, verify it, and remove it cleanly if it is not for you.",
 wrap(h1("Install Markhor")+f"""
<h2>Before you start</h2>
<p>Debian or Ubuntu, amd64, an X11-capable display manager, and your current desktop left exactly where it is. Markhor installs as an additional session; it does not replace anything.</p>
<h2>1. Download and verify</h2>
<p>Get <code>markhor_0.1.1_amd64.deb</code> from <a href="{REL}">GitHub Releases</a> once the release asset is published — the <code>v0.1.1</code> tag is public, and the asset upload was still pending when this page was updated on 17 December 2026. Do not use a 0.1 package: its dependency bug made it not installable on Ubuntu. The package SHA-256 is printed on the <a href="downloads.html">downloads page</a>; check yours against it.</p>
<pre><code>sha256sum markhor_0.1.1_amd64.deb</code></pre>
<h2>2. Install</h2>
<pre><code>sudo apt install ./markhor_0.1.1_amd64.deb</code></pre>
<p>Use <code>apt</code>, not plain <code>dpkg -i</code>: apt pulls the dependencies (fonts-inter, libpam, cairo/pango, librsvg2-bin, x11-xserver-utils).</p>
<h2>3. Log in</h2>
<p>Log out, open your display manager's session menu, and pick <strong>Markhor</strong>. From a TTY, <code>markhor</code> starts the supervisor. The screen before login still belongs to your display manager — Markhor has no greeter of its own yet.</p>
<h2>If something looks wrong</h2>
<ul><li>Remote or virtual session? The compositor-off path is supported; <code>comp_mode</code> in <code>~/.config/markhor/wm.toml</code> takes <code>auto</code>, <code>on</code> or <code>off</code> and applies at next login.</li>
<li>Check whether it also happens with default config: rename <code>~/.config/markhor</code> aside, test, put it back. Never delete it.</li>
<li>Then <a href="{GH}/issues">open an issue</a> with your version, distro, compositor state and a screenshot.</li></ul>
<h2>Remove</h2>
<pre><code>sudo apt remove markhor</code></pre>
<p>Your configuration in <code>~/.config/markhor</code> is left alone.</p>"""))

page("guide-customisation.html","Customisation guide","Markhor tokens: theme.toml, metrics.toml, presets, Theme Editor, Dock and login screen, all live-reloaded.",
 wrap(h1("Customisation","Everything visual is a token. Save a file, and the desktop repaints — no logout, no restart.")+f"""
<h2>Quick start</h2>
<pre><code># ~/.config/markhor/theme.toml
[colors]
accent = "#ff6482"
selection = "#ff6482"</code></pre>
<pre><code># ~/.config/markhor/metrics.toml
list_row_height = 34
spacing_md = 14
dock_icon_size = 56</code></pre>
<p>Save both. Panel, Dock, menus and apps repaint within a second. Or do the same in <strong>Settings, Theme Editor</strong>: pick a palette colour or type a hex value, drag the geometry sliders. Revert restores the exact files from before you started editing.</p>
<h2>Where things live</h2>
<p>All user configuration is in <code>~/.config/markhor/</code>. Files are created on first write; missing files mean built-in defaults. You only write the keys you change — resolution order is built-in defaults, then <code>theme.toml</code>, then <code>metrics.toml</code>.</p>
<table><tr><th>File</th><th>Controls</th></tr>
<tr><td><code>theme.toml</code></td><td>Mode, icon and cursor theme, cursor size, wallpaper, GTK theme, all colours</td></tr>
<tr><td><code>metrics.toml</code></td><td>Metric overrides: radii, spacing, row heights, durations</td></tr>
<tr><td><code>dock.toml</code></td><td>Icon size, magnification, auto-hide, <code>reserve_space</code> (default false — floating overlay), minimise effect, pins</td></tr>
<tr><td><code>panel.toml</code> / <code>control.toml</code></td><td>Which menu bar and Control Hub items show</td></tr>
<tr><td><code>corners.toml</code></td><td>Hot Edges: what each corner does</td></tr>
<tr><td><code>login.toml</code></td><td>Login/lock screen: position, box style, clock, wallpaper, greeting, accent, power buttons</td></tr>
<tr><td><code>themes/*.toml</code></td><td>Your saved presets</td></tr></table>
<h2>Presets</h2>
<p>Markhor Light and Markhor Dark ship as complete theme and metrics sets, with more example themes in the repository. Save your own from the Theme Editor and share the TOML file — a theme is a text file, not a package.</p>
<h2>The login screen</h2>
<p>Settings, Login Screen restructures the real PAM lock screen with a live preview: login box position and offsets, card, minimal or no box, user picture, clock, its own wallpaper, logo, greeting, accent and power buttons.</p>
<p>This website uses the desktop's own tokens, by the way: the same colours, card radius, Dock radius and spacing scale as Markhor Light and Dark.</p>
<p>Full token table, positioning and recipes: <a href="{GH}/blob/dev/docs/CUSTOMISATION.md">docs/CUSTOMISATION.md</a>. Day-to-day use: <a href="{GH}/blob/dev/docs/USER-GUIDE.md">docs/USER-GUIDE.md</a>.</p>"""))

page("guide-development.html","Development guide","Build Markhor from source: Rust workspace layout, IPC, plugins, packaging and proof gates.",
 wrap(h1("Development","Rust 2021 workspace, GPL-3.0-or-later, branch dev.")+f"""
<h2>Build</h2>
<p>Debian/Ubuntu, X11. A Rust toolchain plus cairo/pango development libraries, <code>librsvg2-bin</code>, <code>fonts-inter</code> and PAM headers (or the system libpam).</p>
<pre><code>git clone -b dev {GH}.git
cd Markhor
cargo build --release   # CARGO_BUILD_JOBS=2 on small machines
cargo test
sh scripts/package.sh   # builds markhor_&lt;version&gt;_&lt;arch&gt;.deb</code></pre>
<p><code>cargo test</code> does not rebuild binary targets — run an explicit <code>cargo build</code> before executing a binary after a test-only run. That one has bitten us.</p>
<h2>Layout</h2>
<table><tr><th>Crate</th><th>Role</th></tr>
<tr><td>markhor-core</td><td>Paths, TOML config, hardware probes, .desktop scanning</td></tr>
<tr><td>markhor-x11</td><td>X11 helpers (x11rb): atoms, ARGB windows, cursors</td></tr>
<tr><td>markhor-ipc</td><td>Length-prefixed JSON over Unix sockets</td></tr>
<tr><td>markhor-theme</td><td>Theme and metrics tokens, live reload, XSETTINGS</td></tr>
<tr><td>markhor-render</td><td>cairo/pango drawing, icon cache</td></tr>
<tr><td>markhor-wm</td><td>Window manager, compositor, Places, Mission Deck</td></tr>
<tr><td>markhor-session</td><td>Supervisor and the <code>markhor</code> entry; plugin host</td></tr>
<tr><td>panel / dock / launcher</td><td>Menu bar, Dock, Markpad and Moonlight</td></tr>
<tr><td>settings / files / widgets</td><td>Settings, Minder, desktop widgets</td></tr>
<tr><td>notify / control / lock</td><td>Notice Center, Control Hub, lock screen</td></tr>
<tr><td>markhorctl</td><td>CLI over IPC</td></tr></table>
<p>Plus a crate per first-party app, and an example plugin.</p>
<h2>IPC and plugins</h2>
<p>Sockets live in <code>$XDG_RUNTIME_DIR/markhor/&lt;name&gt;.sock</code>; messages are u32-LE length-prefixed JSON. <code>markhorctl</code> is the reference client. A plugin is any process listed in <code>~/.config/markhor/plugins.toml</code>; the session supervises it and restarts it on crash.</p>
<h2>Proofs are the definition of done</h2>
<p><code>scripts/</code> holds scripted Xvfb screenshot and interaction gates, plus audits for hard-coded values, settings wiring, text scale, spacing, glyphs and icon packs. If you change behaviour, run the nearest proofs and look at the screenshots they produce — a green exit code with an ugly screenshot is not done.</p>
<p>Technical traps in full: <a href="{GH}/blob/dev/docs/DEVELOPMENT.md">docs/DEVELOPMENT.md</a>.</p>"""))

page("contributing.html","Contributing","Report issues, send fixes and themes to Markhor — branch from dev, pull request to dev.",
 wrap(h1("Contributing","Finding a bug and reporting it clearly is a real contribution, not an annoyance.")+f"""
<p>Markhor started as a hobby and is developed with AI-assisted coding, directed and tested by a human. Errors are expected. Issues, fixes, themes, docs and screenshots are all welcome. Contributions are licensed GPL-3.0-or-later.</p>
<h2>Reporting an issue</h2>
<ul><li>Markhor version (<code>markhor --version</code>), distro and version, and whether the compositor is on or off.</li>
<li>What you did, what you expected, what happened. A screenshot is worth a paragraph for anything visual.</li>
<li>Whether it also happens with default config (rename <code>~/.config/markhor</code> aside — never delete it).</li>
<li>Log lines with passwords, tokens and private details removed.</li></ul>
<h2>Pull requests</h2>
<ul><li>Branch from <strong>dev</strong>, open the pull request against <strong>dev</strong>. There is no main workflow.</li>
<li>One change per pull request, and say how you tested it: test counts, proofs run, screenshots for visual work.</li>
<li>No build output, .deb files, logs, secrets or private addresses.</li>
<li>Update the docs in the same pull request, including known limits.</li></ul>
<h2>House rules</h2>
<ul><li>Tokens, not numbers. New value? Add a token and document it.</li>
<li>One balanced spacing system; measure it in screenshots.</li>
<li>No dead toggles, no faked readings, no fake success messages.</li>
<li>Real controls with preview and Apply/Cancel; human-readable names.</li>
<li>Never ask for permission unless genuinely required. The GUI never runs as root.</li>
<li>No black or white broken spaces, light or dark, compositor on or off.</li>
<li>No Apple code, artwork, fonts or assets, ever.</li></ul>
<p>Full text: <a href="{GH}/blob/dev/CONTRIBUTING.md">CONTRIBUTING.md</a>.</p>"""))

# ---------- Donate / FAQ / Licence / About / 404 ----------
page("donate.html","Donate","Markhor donation links are not set up yet. Here is what actually helps right now.",
 wrap(h1("Donate","Honest answer first: there is nowhere to send money yet.")+f"""
<p>Donation links for Markhor have not been set up. Rather than invent a button, an account, or a payment link that goes somewhere unverified, this page says so. When Mahtab sets up official links, they will appear here and in the repository — and only there. If you see a Markhor donation link anywhere else, it is not ours.</p>
<h2>What helps more than money right now</h2>
<div class="not-prose mt-6 grid gap-4 sm:grid-cols-3">
{card("sparkles","Star it","A star on GitHub is how other people find a small project.",GH)}
{card("monitor","Test it","Real hardware and other distros are exactly what 0.1.1 has not seen enough of.","guide-install.html")}
{card("users","Fix something","Issues, themes, docs and code, all to the dev branch.","contributing.html")}
</div>
<h2>Why no links yet</h2>
<p>Markhor is a hobby project by one person, and 0.1 shipped in December 2026. Taking money before there is a proper, verified channel for it would be the wrong order. This page is structured so the links can be added the day they exist.</p>
<p>Markhor is free software and stays that way either way: GPL-3.0-or-later, no paid edition, nothing held back.</p>""", "max-w-4xl"))

QA = [
 ("Is it stable?","No — 0.1 was the first tagged release of a hobby project and 0.1.1 is a same-day fix release. It is usable and heavily proof-tested, with hundreds of unit tests and scripted screenshot gates, but expect rough edges and bugs the proofs did not catch. Keep your previous session installed."),
 ("Does it support Wayland?","No. Markhor is an X11 session with its own window manager and compositor. It does not replace a Wayland compositor, and no Wayland session is promised."),
 ("Which distros?","The .deb targets Debian and Ubuntu, amd64, and that is where testing has mainly happened — including compositor-off remote sessions. You can build from source elsewhere; expect to find bugs, and please report them."),
 ("Is there a Markhor operating system?","Not yet, and not on this site. This is the desktop. A separate Markhor OS is planned for later and will have its own site when there is something real to show; there is no ISO to download today."),
 ("Is this affiliated with Apple?","No. Markhor is an independent open-source project by NXTSDEV, not affiliated with, endorsed by, or sponsored by Apple Inc. It is macOS-inspired and contains no Apple code, artwork, fonts or assets. Its name, logo and feature names are its own."),
 ("Was it written by AI?","Partly, and stated plainly. AI-assisted coding, human-directed by Mahtab: design decisions, testing, screenshots sent back for fixes, and the final say are human; a lot of the code is written with AI assistance, then built, tested and proof-gated. You can run the tests and proofs yourself."),
 ("Will it replace my current desktop?","No. It installs as an extra session in your display manager. Your existing desktop stays installed and selectable, and removing Markhor leaves your configuration alone."),
 ("Why does the login screen still look like LightDM?","Markhor ships no display-manager greeter yet. The customisable login screen is its PAM lock screen; opt-in greeter styling files ship in /usr/share/markhor/greeter, never auto-applied."),
 ("Can I change how it looks?","Almost everything. Colours, radii, spacing, row heights, durations, Dock behaviour, hot corners and the lock screen are live-reloaded TOML tokens, with a Theme Editor in Settings. See the customisation guide."),
 ("How much does it cost?","Nothing. GPL-3.0-or-later, no paid edition. Donation links are not set up yet."),
]
page("faq.html","FAQ","Is Markhor stable, does it do Wayland, is there an OS, was it AI-assisted — answered honestly.",
 f'<div class="mx-auto max-w-3xl px-4 py-12 sm:px-6 sm:py-16">{h1("Questions","Short answers, including the ones that are no.")}<div class="mt-10 space-y-3">'
 + "".join(f'<details class="rounded-widget border border-mborder bg-msurface p-5 shadow-card dark:border-dborder dark:bg-dsurface"><summary class="cursor-pointer font-semibold">{q}</summary><p class="mt-3 leading-relaxed text-msub dark:text-dsub">{a}</p></details>' for q,a in QA)
 + "</div></div>")

page("licence.html","Licence and credits","Markhor is GPL-3.0-or-later. WhiteSur, MacTahoe, Lucide, Feather, Bootstrap Icons and Inter credits.",
 wrap(h1("Licence and credits")+f"""
<p>Markhor's own code, artwork, wallpapers, app icons and logo are <strong>GPL-3.0-or-later</strong>, © NXTSDEV and contributors. This website is GPL-3.0. Bundled third-party assets keep their own licences; every one allows redistribution and modification, and share-alike assets stay under their own licence.</p>
<table><tr><th>Project</th><th>Author</th><th>Licence</th></tr>
<tr><td><a href="https://github.com/vinceliuice/WhiteSur-icon-theme">WhiteSur icon theme</a></td><td>Vince Liuice</td><td>GPL-3.0</td></tr>
<tr><td><a href="https://github.com/vinceliuice/MacTahoe-icon-theme">MacTahoe icon theme</a></td><td>Vince Liuice</td><td>GPL-3.0</td></tr>
<tr><td><a href="https://github.com/vinceliuice/WhiteSur-cursors">WhiteSur cursors</a></td><td>Vince Liuice</td><td>GPL-3.0</td></tr>
<tr><td><a href="https://github.com/lucide-icons/lucide">Lucide icons</a></td><td>Lucide Contributors</td><td>ISC</td></tr>
<tr><td><a href="https://github.com/feathericons/feather">Feather icons</a> (Lucide subset)</td><td>Cole Bemis</td><td>MIT</td></tr>
<tr><td><a href="https://github.com/twbs/icons">Bootstrap Icons</a></td><td>The Bootstrap Authors</td><td>MIT</td></tr>
<tr><td><a href="https://github.com/rsms/inter">Inter</a> (system font, not bundled)</td><td>Rasmus Andersson</td><td>SIL OFL 1.1</td></tr>
<tr><td>Rust dependencies</td><td>crates.io authors</td><td>MIT / Apache-2.0 / BSD / Zlib and others</td></tr></table>
<p>No sounds, fonts or third-party source code are bundled with the desktop. Full audit, pinned commits and hashes: <a href="{GH}/blob/dev/THIRD_PARTY.md">THIRD_PARTY.md</a>. This site uses a Lucide icon subset (ISC), Markhor's own logo, wallpapers and screenshots, and Tailwind CSS (MIT) at build time.</p>
<h2>No warranty and no liability</h2>
{LEGAL}
{MANUAL_BLURB}
<h2>Disclaimer</h2>
<p>Markhor is an independent open-source project by NXTSDEV. It is not affiliated with, endorsed by, or sponsored by Apple Inc. macOS and other Apple product names are trademarks of Apple Inc., mentioned only to describe what inspired the design. Third-party names and icons in the credited icon themes belong to their respective owners and are used only to identify the applications they launch.</p>"""))

page("about.html","About NXTSDEV","Markhor is made by Mahtab, NXTSDEV — a hobby desktop, human-directed, AI-assisted.",
 wrap(h1("About","Markhor is made by Mahtab, working as NXTSDEV.")+f"""
<p>It began as a hobby: could one person build the desktop they actually wanted — familiar, calm, and customisable down to the last radius — instead of theming someone else's? Well over two hundred numbered development versions later, 0.1 is the first release with a name of its own.</p>
<p>The name matters. The markhor is the national animal of Pakistan, a wild goat that climbs where other things do not. Minder, Moonlight, Markpad, Mission Deck, Places, Hot Edges and the Magic Lamp follow the same idea: familiar enough to use on day one, honest enough to be ours.</p>
<h2>How the work is done</h2>
<p>AI-assisted coding, human-directed. Design, direction, testing and the final say are human; a lot of the code is written with AI assistance and then has to survive unit tests, scripted screenshot gates, spacing audits and a person looking at the result and saying no. Known limits are written down in the repository rather than smoothed over, on this site as well.</p>
<h2>Find the project</h2>
<ul><li><a href="{GH}">github.com/mahtab2003/Markhor</a> — branch <code>dev</code></li>
<li><a href="{GH}/issues">Issues</a> — bug reports welcome</li>
<li><a href="contributing.html">Contributing</a> — how to help</li></ul>
<p>No user counts, download figures or testimonials are claimed here, because there are none to claim yet. 0.1 is where it starts.</p>"""))

page("404.html","Page not found","That page is not here.",
 f'<div class="mx-auto max-w-3xl px-4 py-24 text-center sm:px-6"><img src="assets/logo/markhor-circle.svg" alt="" class="mx-auto h-24 w-24 dark:hidden"><img src="assets/logo/markhor-circle-white.svg" alt="" class="mx-auto hidden h-24 w-24 dark:block">'
 f'<h1 class="mt-6 text-4xl font-bold tracking-tight">This Place is empty.</h1><p class="mt-3 text-msub dark:text-dsub">That page does not exist — or does not exist yet.</p>'
 f'<div class="mt-8 flex flex-wrap justify-center gap-3"><a class="{BTN}" href="index.html">Home</a><a class="{BTN2}" href="downloads.html">Downloads</a></div></div>')
print("built")
