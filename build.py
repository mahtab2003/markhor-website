#!/usr/bin/env python3
"""Markhor desktop website builder. Plain HTML out, in the repo root
(so GitHub Pages can serve the branch root directly). No server, no JS framework.
Run: python3 build.py && ./node_modules/.bin/tailwindcss -i src/input.css -o assets/site.css --minify
(or: npm run build)"""
import pathlib, re
R = pathlib.Path(__file__).parent
GH = "https://github.com/mahtab2003/Markhor"
REL = GH + "/releases"
REL011 = GH + "/releases/tag/v0.1.1"  # published 2026-12-17; assets verified by HEAD (200) 2026-12-17
DL011 = GH + "/releases/download/v0.1.1"
DEB_URL = DL011 + "/markhor_0.1.1_amd64.deb"   # 25,029,046 bytes
SUMS_URL = DL011 + "/SHA256SUMS-0.1.1"          # 90 bytes; contains the SHA below
MANUAL_URL = "assets/markhor-manual.pdf"  # clean 41-page PDF; same file attached to the v0.1.1 release (replaced 2026-12-17)
SHA = "92d43fcc4d111d862dc341fec3aa88afcccd62d66d9dbc5e21339889efe20fa9"  # markhor_0.1.1_amd64.deb, computed locally 2026-12-17
SIZE = "25,029,046 bytes (23.9 MiB)"

MANUAL = "assets/markhor-manual.pdf"  # 41 pages, 2.0 MB, Markhor 0.1
LEGAL = '<div class="card card-flow block-top text-sm leading-relaxed"><p class="font-bold">No warranty. No liability.</p><p class="mt-3"><strong>Markhor is a hobby project</strong>, developed with AI-assisted coding under human\ndirection by Mahtab Hassan (NXTSDEV). <strong>Errors and issues are expected.</strong> It is a first\nrelease, not a stable or commercially supported product, and no support, maintenance or fitness for\nany particular purpose is promised.</p>\n<p class="mt-3">Markhor, this manual and the Markhor website are provided <strong>“AS IS”, without warranty of any\nkind, express or implied</strong> — including, but not limited to, any implied warranties of\nmerchantability, fitness for a particular purpose, title or non-infringement. The entire risk as to\nthe quality and performance of the software is with you.</p>\n<p class="mt-3"><strong>NXTSDEV, Mahtab Hassan and the contributors retain no liability whatsoever for damages of\nany sort arising from the use, installation, inability to use, or misuse of Markhor</strong> — including\ndata loss or corruption, system or hardware damage, loss of profits or any other financial loss,\nbusiness interruption, loss of goodwill, and any indirect, incidental, special, exemplary or\nconsequential damages — <strong>even if advised of the possibility of such damages</strong>. If the\nsoftware proves defective, you assume the entire cost of any servicing, repair or correction.</p>\n<p class="mt-3"><strong>Use it entirely at your own risk. Back up your data before installing</strong>, keep your\nexisting desktop session installed, and try Markhor in a virtual machine or a second session first if\nthe machine matters to you.</p>\n<p class="mt-3">This notice is aligned with <strong>sections 15 (Disclaimer of Warranty) and 16 (Limitation of\nLiability) of the GNU General Public License, version 3</strong>, under which Markhor is licensed\n(GPL-3.0-or-later). The full licence text is in the repository. Where applicable law does not allow a\nlimitation of liability in full, liability is limited to the greatest extent that law permits.</p></div>'
MANUAL_BLURB = """<h2>The complete manual (PDF)</h2>
<p>One document, five books: <strong>Getting Started Guide, Instruction Manual and Guide, Operating Instructions, Reference Manual</strong> (every configuration file, all 220 metric tokens, <code>markhorctl</code>) and <strong>Service and Repair Manual</strong> — plus the licence and the no-liability terms. 41 pages, A4, for Markhor 0.1.</p>
<p><a href="assets/markhor-manual.pdf"><strong>Download markhor-manual.pdf</strong></a> (2.0 MB). Read the notice on page 3 before installing.</p>"""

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
    DRAWER = [("Preview","preview.html","image"),("Downloads","downloads.html","zap"),("Releases","releases.html","check"),
     ("Guides","guides.html","file-text"),("Blog","blog.html","globe"),("FAQ","faq.html","search"),
     ("Donate","donate.html","sparkles"),("Archives","archives.html","folder"),
     ("Contributing","contributing.html","users"),("About NXTSDEV","about.html","monitor")]
    mnav = "".join(f'<a class="drawer-link" href="{u}"{" aria-current=\"page\"" if u==slug else ""}><span class="drawer-icon">{icon(i,"h-5 w-5")}</span>{t}<span class="ml-auto text-msub dark:text-dsub">{icon("chevron-right","h-4 w-4")}</span></a>' for t,u,i in DRAWER)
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
<div class="m-gutter mx-auto flex h-14 m-shell items-center gap-2">
<a href="index.html" class="flex shrink-0 items-center gap-2.5 font-bold tracking-tight">
<img src="assets/logo/markhor-circle.svg" alt="" class="h-8 w-8 dark:hidden"><img src="assets/logo/markhor-circle-white.svg" alt="" class="hidden h-8 w-8 dark:block">
<span>Markhor</span><span class="hidden rounded-full bg-black/5 px-2 py-0.5 text-xs font-semibold text-msub dark:bg-white/10 dark:text-dsub sm:inline">0.1.1</span></a>
<nav class="ml-auto hidden items-center lg:flex" aria-label="Main">{nav}
<a class="ml-2 rounded-full bg-maccent px-4 py-1.5 text-sm font-semibold text-white hover:brightness-110 dark:bg-daccent" href="{GH}">GitHub</a></nav>
<div class="ml-auto flex items-center gap-1 lg:ml-2">
<button id="theme" type="button" aria-label="Toggle light or dark theme" class="rounded-full p-2 hover:bg-black/5 dark:hover:bg-white/10"><span class="dark:hidden">{icon('moon')}</span><span class="hidden dark:inline">{icon('sun')}</span></button>
<button id="menu" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="drawer" aria-haspopup="dialog" class="rounded-full p-2 hover:bg-black/5 dark:hover:bg-white/10 lg:hidden"><svg class="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
</div></div>
</header>
<div id="drawer-backdrop" class="drawer-backdrop" aria-hidden="true"></div>
<aside id="drawer" class="drawer" role="dialog" aria-modal="true" aria-label="Menu" aria-hidden="true">
<div class="flex items-center gap-2.5 border-b border-mborder/70 p-4 dark:border-dborder/70">
<img src="assets/logo/markhor-circle.svg" alt="" class="h-9 w-9 dark:hidden"><img src="assets/logo/markhor-circle-white.svg" alt="" class="hidden h-9 w-9 dark:block">
<div class="leading-tight"><p class="font-bold tracking-tight">Markhor</p><p class="text-xs text-msub dark:text-dsub">0.1.1 · Linux (X11) · Rust</p></div>
<button id="drawer-close" type="button" aria-label="Close menu" class="ml-auto rounded-full bg-black/5 p-2 hover:bg-black/10 dark:bg-white/10 dark:hover:bg-white/15"><svg class="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
</div>
<nav class="space-y-1 p-3" aria-label="Menu">{mnav}</nav>
<div class="mt-auto border-t border-mborder/70 p-4 dark:border-dborder/70">
<a class="flex items-center justify-center gap-2 rounded-full bg-maccent px-5 py-3 font-semibold text-white dark:bg-daccent" href="{GH}">{icon('cpu','h-5 w-5')} Markhor on GitHub</a>
<p class="mt-3 text-center text-xs leading-relaxed text-msub dark:text-dsub">Free software, GPL-3.0-or-later.<br>A hobby project by NXTSDEV.</p>
</div></aside>
<main id="main">{body}</main>
<footer class="border-t border-mborder dark:border-dborder">
<div class="m-page grid m-shell gap-8 sm:grid-cols-2 lg:grid-cols-5">
<div><div class="flex items-center gap-2.5 font-bold"><img src="assets/logo/markhor-circle.svg" alt="" class="h-8 w-8 dark:hidden"><img src="assets/logo/markhor-circle-white.svg" alt="" class="hidden h-8 w-8 dark:block">Markhor</div>
<p class="mt-3 text-sm leading-relaxed text-msub dark:text-dsub">A macOS-inspired desktop environment for Linux (X11), written in Rust. By NXTSDEV.</p></div>
{foot}</div>
<div class="m-gutter mx-auto m-shell space-y-2 border-t border-mborder py-6 text-xs leading-relaxed text-msub dark:border-dborder dark:text-dsub">
<p>Markhor is free software under the GPL-3.0-or-later. This website is GPL-3.0. UI icons: Lucide (ISC). See <a class="underline" href="licence.html">licence and credits</a>.</p>
<p><strong>No warranty, no liability.</strong> Markhor is a hobby project, provided “AS IS” without warranty of any kind. NXTSDEV, Mahtab Hassan and the contributors retain no liability for any damages of any sort — including data loss, system or hardware damage and financial loss — even if advised of the possibility. Use it entirely at your own risk and back up your data first. <a class="underline" href="licence.html">Full notice</a> · <a class="underline" href="assets/markhor-manual.pdf">Manual (PDF)</a></p>
<p>Markhor is an independent open-source project by NXTSDEV. It is not affiliated with, endorsed by, or sponsored by Apple Inc. macOS is a trademark of Apple Inc., mentioned only to describe what inspired the design. Markhor contains no Apple code, artwork, fonts or assets.</p>
</div></footer>
<script>
document.getElementById('theme').onclick=function(){{var d=document.documentElement.classList.toggle('dark');try{{localStorage.setItem('markhor-theme',d?'dark':'light')}}catch(e){{}}}};
var m=document.getElementById('menu'),d=document.getElementById('drawer'),
 bd=document.getElementById('drawer-backdrop'),x=document.getElementById('drawer-close'),open=false;
function setDrawer(o){{open=o;d.classList.toggle('open',o);bd.classList.toggle('open',o);
 d.setAttribute('aria-hidden',String(!o));m.setAttribute('aria-expanded',String(o));
 document.body.classList.toggle('drawer-locked',o);
 ['header','main','footer'].forEach(function(s){{var e=document.querySelector(s);if(e&&'inert' in e)e.inert=o}});
 if(o){{x.focus()}}else{{m.focus()}}}}
m.onclick=function(){{setDrawer(true)}};
x.onclick=function(){{setDrawer(false)}};
bd.onclick=function(){{setDrawer(false)}};
d.addEventListener('click',function(e){{if(e.target.closest('a'))setDrawer(false)}});
document.addEventListener('keydown',function(e){{if(!open)return;
 if(e.key==='Escape'){{setDrawer(false);return}}
 if(e.key!=='Tab')return;
 var f=[].slice.call(d.querySelectorAll('a[href],button')).filter(function(el){{return el.offsetParent!==null}});
 if(!f.length)return;var first=f[0],last=f[f.length-1];
 if(e.shiftKey&&document.activeElement===first){{e.preventDefault();last.focus()}}
 else if(!e.shiftKey&&document.activeElement===last){{e.preventDefault();first.focus()}}}});
addEventListener('resize',function(){{if(open&&innerWidth>=1024)setDrawer(false)}});
</script>
</body></html>
"""
    (R/slug).write_text(html); print(slug)

def wrap(c): return f'<div class="prose-m m-page">{c}</div>'  # one shell; prose line length is in CSS
def h1(t, sub=""):
    return f'<h1 class="text-4xl font-bold tracking-tight sm:text-5xl">{t}</h1>' + (f'<p class="mt-4 text-lg leading-relaxed text-msub dark:text-dsub">{sub}</p>' if sub else "")
def shot(src, alt, cap=""):
    return (f'<figure class="overflow-hidden rounded-card border border-mborder bg-msurface shadow-window dark:border-dborder dark:bg-dsurface">'
      f'<div class="flex items-center gap-2 border-b border-mborder px-3.5 py-2.5 dark:border-dborder" aria-hidden="true">'
      f'<span class="h-3 w-3 rounded-full bg-close"></span><span class="h-3 w-3 rounded-full bg-min"></span><span class="h-3 w-3 rounded-full bg-max"></span></div>'
      f'<a href="assets/screenshots/{src}"><img src="assets/screenshots/{src}" alt="{alt}" loading="lazy" class="w-full"></a>'
      + (f'<figcaption class="shot-caption text-sm text-msub dark:text-dsub">{cap}</figcaption>' if cap else "") + "</figure>")
def card(ic, t, d, href=""):
    inner = f'<div class="mb-3 inline-flex rounded-xl2 bg-maccent/10 p-2.5 text-maccent dark:bg-daccent/15 dark:text-daccent">{icon(ic,"h-6 w-6")}</div><h3>{t}</h3><p class="card-text text-sm text-msub dark:text-dsub">{d}</p>'
    cls = "card"
    return f'<a class="{cls} card-link" href="{href}">{inner}</a>' if href else f'<div class="{cls}">{inner}</div>'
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
<div class="m-gutter relative mx-auto m-shell pt-16 text-center sm:pt-24" style="padding-bottom:var(--section-gap)">
<img src="assets/logo/markhor-circle.svg" alt="Markhor logo — a leaping markhor in a circle" class="mx-auto h-28 w-28 drop-shadow-lg dark:hidden sm:h-36 sm:w-36">
<img src="assets/logo/markhor-circle-white.svg" alt="Markhor logo — a leaping markhor in a circle" class="mx-auto hidden h-28 w-28 drop-shadow-lg dark:block sm:h-36 sm:w-36">
<p class="glass mx-auto mt-6 w-fit rounded-full border border-mborder px-3.5 py-1 text-xs font-semibold dark:border-dborder sm:text-sm">Markhor 0.1.1 · fresh-install fixes · 17 December 2026</p>
<h1 class="mx-auto mt-5 max-w-3xl text-4xl font-bold leading-[1.05] tracking-tight sm:text-6xl">A familiar desktop,<br>built from scratch in Rust.</h1>
<p class="mx-auto mt-5 max-w-2xl text-lg leading-relaxed text-mtext/80 dark:text-dtext/85">Markhor is a macOS-inspired desktop environment for Linux (X11): its own window manager and compositor, menu bar, Dock and first-party apps — with every visual value in live-reloaded tokens you can change.</p>
<div class="mt-8 flex flex-wrap justify-center gap-3">
<a class="{BTN}" href="downloads.html">Download 0.1.1</a><a class="{BTN2}" href="preview.html">See it first</a></div>
<p class="mt-4 text-sm text-mtext/75 dark:text-dtext/80">Free software, GPL-3.0-or-later · Debian / Ubuntu .deb · X11 · a hobby project, so expect rough edges<br><a class="underline" href="{REL011}">Markhor 0.1.1 on GitHub Releases</a> · <a class="underline" href="{DEB_URL}">markhor_0.1.1_amd64.deb</a></p>
<div class="mx-auto mt-12 max-w-4xl text-left">{shot("desktop-light.png","Markhor 0.1 desktop in light mode: menu bar, aurora wallpaper, clock and calendar widgets, floating Dock")}</div>
</div></section>
<div class="m-sections">
<section>
<h2 class="text-3xl font-bold tracking-tight">Its own names, its own code</h2>
<p class="mt-3 max-w-2xl leading-relaxed text-msub dark:text-dsub">Close enough to feel familiar, ours enough to be honest. No Apple code, artwork, fonts or assets — Markhor is named for the spiral-horned wild goat of the Hindu Kush, the national animal of Pakistan.</p>
<div class="card-grid sm:grid-cols-2 lg:grid-cols-3">{''.join(card(*f) for f in FEATURES)}</div>
</section>
<section><div class="split-grid lg:grid-cols-2">
<div><h2 class="text-3xl font-bold tracking-tight">A Dock that floats over your work</h2>
<p class="mt-3 leading-relaxed text-msub dark:text-dsub">Pinned and running apps, magnification, drag to resize, auto-hide, Trash — and by default a floating overlay, so a maximised app uses the whole screen instead of stopping above a reserved band. Reserved space is one toggle away if you prefer it.</p>
<p class="mt-3 leading-relaxed text-msub dark:text-dsub">First-party apps included: {APPS}.</p>
<a class="mt-5 inline-flex items-center gap-1 font-semibold text-maccent dark:text-daccent" href="guide-customisation.html">Make it yours {icon('chevron-right','h-4 w-4')}</a></div>
{shot("dock-overlay.png","Markhor Dock floating over a maximised window in dark mode, compositor off","Real proof screenshot, dark, compositor off — the remote-session path.")}
</div></section>
<section>
<h2 class="text-3xl font-bold tracking-tight">The everyday details are the point</h2>
<p class="mt-3 max-w-2xl leading-relaxed text-msub dark:text-dsub">A desktop is not its screenshot. It is the password sheet at midnight, the terminal split you reach for without thinking, and whether a setting tells you the truth about your hardware.</p>
<div class="card-grid sm:grid-cols-2 lg:grid-cols-3">
{card("cpu","A terminal that splits","Ctrl+Alt+D splits side by side, Ctrl+Alt+E stacked, Ctrl+Shift+T opens a tab in the same folder. Each pane opens where you already are, and closing the window ends its panes — nothing is left running behind it.")}
{card("shield","Passwords stay with polkit","When a system action needs an administrator, Markhor shows its own authentication sheet — but the password goes only to polkit's setuid helper, which checks it via PAM. Markhor never verifies or stores it, and the GUI never runs as root.")}
{card("sliders-horizontal","Honest hardware, always","A Wi-Fi, Bluetooth, brightness or battery tile exists only when a probe says the hardware is really there. When it is not, the tile says so instead of faking a toggle. A control that changes nothing is a release blocker here.")}
{card("search","Moonlight does arithmetic","Type 2+3*4, (1+2)^3, 10 km to mi or 100 c to f and the answer is the top result. The same box searches applications, files in your home directory, notes and contacts.")}
{card("layout-grid","Places, not pile-ups","Mission Deck (F3) shows every window on the current Place as a live thumbnail. Ctrl+arrow switches Places, each can carry its own wallpaper, and Hot Edges put the overview in a corner of your screen.")}
{card("zap","Scriptable from the shell","markhorctl drives a running session over IPC — tile a window, switch Place, open Notice Center, set dark mode, ask the session what it is running. Plugins are supervised processes, restarted if they crash.")}
</div></section>
<section>
<h2 class="text-3xl font-bold tracking-tight">Is Markhor for you yet?</h2>
<p class="mt-3 max-w-2xl leading-relaxed text-msub dark:text-dsub">An honest answer saves you an evening. Markhor 0.1.1 is a first release of a hobby project, and both columns below are true at the same time.</p>
<div class="card-grid md:grid-cols-2">
<div class="card"><h3>Try it now if</h3><ul class="card-list text-sm leading-relaxed text-msub dark:text-dsub">
<li>You run Debian or Ubuntu on X11 and can keep your current session installed beside it.</li>
<li>You like a familiar, calm desktop and want every colour, radius and spacing value in text files you control.</li>
<li>You work over a remote session — the compositor-off path is first-class, not an afterthought.</li>
<li>You enjoy finding bugs in young software and saying exactly what happened.</li></ul></div>
<div class="card"><h3>Wait, or use a VM, if</h3><ul class="card-list text-sm leading-relaxed text-msub dark:text-dsub">
<li>You need Wayland. Markhor is X11 only, and no Wayland session is promised.</li>
<li>The machine must never surprise you. A mature desktop is the right tool for that job today.</li>
<li>You depend on a Secret Service, wallpaper Span, per-display wallpapers or a matching login greeter — none of those exist yet.</li>
<li>Your setup is an unusual distro, HiDPI mix or multi-GPU machine. It will probably find bugs; reports are welcome, patience required.</li></ul></div>
</div></section>
<section>
<div class="card">
<h2 class="text-2xl font-bold tracking-tight">Read this before you install</h2>
<p class="card-lead max-w-3xl text-msub dark:text-dsub">This project was started as a <strong class="text-mtext dark:text-dtext">hobby</strong>, so errors and issues are expected. It is built with <strong class="text-mtext dark:text-dtext">AI-assisted coding, human-directed by Mahtab (NXTSDEV)</strong> — the design decisions, testing and final say are human; a lot of the code is written with AI assistance, then built, tested and proof-gated. 0.1 was the first tagged release and 0.1.1 is a same-day fix release, not a stable one. Keep your previous session installed, or try it in a VM first.</p>
<div class="mt-6 flex flex-wrap gap-3"><a class="{BTN}" href="guide-install.html">Install guide</a><a class="{BTN2}" href="faq.html">Honest FAQ</a></div>
</div></section></div>"""
page("index.html","Markhor desktop","Markhor 0.1.1 — a macOS-inspired desktop environment for Linux (X11), written in Rust. Free software, GPL-3.0-or-later, by NXTSDEV.",home)

# ---------- Preview ----------
SHOTS = [
 ("desktop-light.png","Markhor desktop, light mode","Desktop, light — menu bar, widgets, floating Dock. 0.1."),
 ("desktop-dark-comp-off.png","Markhor desktop, dark mode with compositor off","Desktop, dark, compositor off — as in a remote session. 0.1."),
 ("about-light.png","Settings About page showing Markhor 0.1, light","Settings, About. 0.1."),
 ("about-dark.png","Settings About page, dark","Settings, About, dark. 0.1."),
 ("settings-moonlight.png","Moonlight settings in System Settings","System Settings — Moonlight. 0.1."),
 ("start-menu.png","The Markhor menu open from the menu bar","The Markhor menu. 0.1."),
 ("lock-minimal.png","Minimal lock screen, light, demo user Alex","Lock screen, Minimal — no box, one centred column over a soft scrim, frosted-glass field. 0.1.2 (in development), demo user Alex."),
 ("lock-left-minimal.png","Left Minimal lock screen, demo user Alex","Lock screen, Left Minimal — date, clock, picture, name and field share one left edge. 0.1.2 (in development)."),
 ("lock-dark.png","Minimal lock screen, dark, compositor off","Lock screen, Minimal, dark, compositor off. 0.1.2 (in development)."),
 ("login-settings.png","Login Screen settings, Minimal preset, with live preview","Settings, Login Screen, Minimal preset, with live preview. 0.1.2 (in development)."),
 ("dock-overlay.png","Dock floating over a maximised window","Dock overlay over a maximised app, dark, compositor off."),
]
page("preview.html","Preview","Real scripted proof screenshots of Markhor 0.1.1 and 0.1.2 in development — desktop, Settings, Dock and lock screen, light and dark.",
 f'<div class="m-page">{h1("Preview","Scripted proof screenshots of the real session, not mock-ups. Click any image for the full size. Compositor-off shots are included on purpose: remote sessions are a first-class path.")}'
 f'<div class="card-grid md:grid-cols-2">{"".join(shot(*s) for s in SHOTS)}</div>'
 '<div class="card block-top"><h3>What these screenshots do and do not prove</h3>'
 '<p class="card-lead text-sm leading-relaxed text-msub dark:text-dsub">They are output of the scripted proof gates in the repository, taken from a real session, so the spacing, radii and colours you see are real tokens — desktop and Settings from 0.1, the redesigned Minimal and Left Minimal login screens from 0.1.2, which is in development on the <code>dev</code> branch and not a published release yet (the download is still 0.1.1). Login screenshots use a demo user, Alex. Compositor-off shots are included, as a remote session renders it. What a screenshot cannot prove is your hardware: brightness keys, Bluetooth, printers and battery reporting are probe-, fixture- or simulation-proved on many setups rather than proved on a wide range of real machines. That list is kept honest on the <a class="underline" href="releases.html">releases page</a>, and the surest preview is a second session or a virtual machine.</p></div></div>')

# ---------- Downloads ----------
page("downloads.html","Downloads","Download Markhor 0.1.1 for Debian and Ubuntu (.deb, amd64), verify the SHA-256, and read the honest requirements.",
 wrap(h1("Downloads","Markhor 0.1.1, 17 December 2026 — fresh-install fixes for the first tagged release. Use this version, not 0.1.")+f"""
<div class="card block-top">
<div class="flex flex-wrap items-center gap-4"><img src="assets/logo/markhor-circle.svg" alt="" class="h-14 w-14 dark:hidden"><img src="assets/logo/markhor-circle-white.svg" alt="" class="hidden h-14 w-14 dark:block">
<div class="min-w-0"><p class="text-xl font-bold">Markhor 0.1.1</p><p class="text-sm text-msub dark:text-dsub">Debian / Ubuntu · amd64 · X11 session</p></div>
<a class="{BTN} w-full justify-center sm:ml-auto sm:w-auto" href="{DEB_URL}">Download the .deb</a></div>
<dl class="mt-6 space-y-3 text-sm">
<div><dt class="font-semibold">Package</dt><dd class="text-msub dark:text-dsub"><code>markhor_0.1.1_amd64.deb</code> — {SIZE}</dd></div>
<div><dt class="font-semibold">SHA-256</dt><dd class="break-all font-mono text-xs leading-relaxed text-msub dark:text-dsub">{SHA}</dd></div>
</dl><p class="card-note text-sm text-msub dark:text-dsub">Published as the <a class="underline" href="{REL011}"><strong>v0.1.1 GitHub Release</strong></a>. The package and its checksums are there: <a class="underline" href="{DEB_URL}"><code>markhor_0.1.1_amd64.deb</code></a>, <a class="underline" href="{SUMS_URL}"><code>SHA256SUMS-0.1.1</code></a>; the <a class="underline" href="{MANUAL_URL}"><code>markhor-manual.pdf</code></a> (the 41-page 0.1 manual, login screenshots refreshed) is hosted on this site below and attached to the release. The checksum in <code>SHA256SUMS-0.1.1</code> is the one printed above; if the checksum you compute differs from it, do not install the file.</p></div>
<h2>In development: 0.1.2</h2>
<p>0.1.2 is on the <code>dev</code> branch, <strong>not a published GitHub Release and not a download here yet</strong> — 0.1.1 above remains the version to install. 0.1.2 redesigns the Minimal and Left Minimal login screens (no box, a soft scrim following one column, frosted-glass password field, quiet mark) and makes proof screenshots use a demo identity only. The login shots on the <a href="preview.html">preview page</a> are from 0.1.2, labelled as such.</p>
<h2>Why not 0.1?</h2>
<p>Plainly: the 0.1 .deb had a dependency (<code>Depends</code>) bug that made it not installable on Ubuntu, and on a fresh install the Dock could show black corners and the desktop widgets could stay hidden. 0.1.1 fixes those fresh-install problems (and a wrapping chip on the Settings About page). If you have a 0.1 package, do not install it — use 0.1.1.</p>
<h2>What you are installing</h2>
<p>One package, one extra session. The .deb brings the window manager and compositor, menu bar, Dock, Minder, Moonlight, Markpad, Mission Deck, Control Hub, Notice Center, System Settings, the PAM lock screen, the Markhor Store, the first-party apps, the <code>markhorctl</code> command and the shipped themes and wallpapers. It does not bring a display manager, it does not remove or reconfigure your current desktop, and it does not run anything as root: privileged work goes through polkit, in Markhor's own authentication sheet.</p>
<p>Your configuration is plain TOML in <code>~/.config/markhor/</code>, created on first write. Copying that directory is a complete backup of your customisation; removing the package leaves it untouched.</p>
<h2>Coming from the pre-rename builds?</h2>
<p>If you ran the project under its earlier working name, your configuration and data are <strong>copied</strong> across automatically on first start, with old binary names in config files rewritten. The old directories are left untouched, nothing already in the new ones is overwritten, and the package declares the old name in <code>Provides</code>, <code>Replaces</code> and <code>Conflicts</code> so apt can sort it out.</p>
<h2>Install</h2>
<pre><code>sha256sum markhor_0.1.1_amd64.deb   # must match the SHA-256 above
# or, with SHA256SUMS-0.1.1 downloaded beside it:
sha256sum -c SHA256SUMS-0.1.1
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
<h2>0.1.2 — in development, not released</h2>
<p>On <code>dev</code> only: redesigned Minimal and Left Minimal login screens, and a demo-identity privacy gate for proof screenshots. No GitHub Release or .deb download yet — <a href="downloads.html">0.1.1 is the download</a>.</p>
<h2>Markhor 0.1.1 — 17 December 2026</h2>
<p>A same-day fix release for problems a fresh install exposed. <strong>Use 0.1.1, not 0.1.</strong></p>
<ul><li><strong>Packaging:</strong> the 0.1 .deb had a dependency (<code>Depends</code>) bug — it named <code>libgobject-2.0-0</code>, which Ubuntu does not ship under that name — that made it not installable on Ubuntu. Fixed.</li>
<li><strong>Black Dock corners</strong> on compositor-off surfaces (depth-24, as on older Xorg and in remote sessions). Fixed.</li>
<li><strong>Hidden desktop widgets:</strong> widgets now sit above the desktop as they should. Fixed.</li>
<li>A wrapping chip on the Settings About page. Fixed.</li></ul>
<p>Package: <code>markhor_0.1.1_amd64.deb</code>, {SIZE}, SHA-256 <code>{SHA}</code>. Published as the <a href="{REL011}">v0.1.1 GitHub Release</a>, with <a href="{DEB_URL}">the .deb</a>, <a href="{SUMS_URL}"><code>SHA256SUMS-0.1.1</code></a> and <a href="{MANUAL_URL}">the manual PDF</a> (same clean PDF on the release and this site). The known issues listed under 0.1 below otherwise still apply, and the 41-page manual is still the 0.1 manual.</p>
<p><a href="downloads.html">Download 0.1.1</a> · <a href="{DEB_URL}">markhor_0.1.1_amd64.deb</a> · <a href="{SUMS_URL}">SHA256SUMS-0.1.1</a> · <a href="{REL011}">GitHub Release v0.1.1</a></p>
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
<h2>How to read this page</h2>
<p>Version numbers go upward and mean what they say: <strong>0.1</strong> was the first tagged release, <strong>0.1.1</strong> is a fix release for what a fresh install exposed, and <strong>0.2</strong> will be the next feature step whenever it is ready. There is no long-term-support branch, no support contract and no promised date — this is one person's hobby project, and a date invented for a web page would help nobody.</p>
<p>What you can rely on is the record. Every version, including the long 0.0.x series before 0.1, has an entry in <code>STATUS.md</code> saying what changed, which proofs ran and what was still broken. When a release has a bug worth warning you about — as 0.1 did — it is stated here in plain words rather than quietly replaced.</p>
<h2>What comes next</h2>
<p>Fixes from real use first. There is no published date for 0.2, and this page will not invent one.</p>"""))

page("archives.html","Archives","The 0.0.x development history behind Markhor 0.1 — recorded version by version, known limits included.",
 wrap(h1("Archives","Before 0.1 there was a long 0.0.x series. It is history, not a download shelf.")+f"""
<p>Markhor was developed in the open in small, numbered steps: well over two hundred 0.0.x development versions, each with its own entry — what changed, which proofs ran, and what was still broken — in <code>STATUS.md</code> in the repository. The project also carried an earlier working name before it became Markhor; configuration and data from those builds are copied across automatically on first start, and the old directories are left untouched.</p>
<h2>What the 0.0.x record actually contains</h2>
<p>Not a changelog of marketing lines. Each numbered version records the defect or feature it addressed, the tokens or components it touched, the unit tests and scripted screenshot or interaction gates that had to pass, and — the useful part — the known limits carried forward. Reading it end to end shows the desktop being argued into shape: spacing systems replaced because buttons touched borders, controls rebuilt because read-only is not a setting, a Dock that learned to float over maximised windows instead of reserving a band.</p>
<p>That record is also the honest answer to "how was this made?" The proofs are in <code>scripts/</code>, the screenshots they produced are in <code>docs/screenshots</code>, and you can run both yourself.</p>
<h2>Why there are no download links here</h2>
<p>The 0.0.x packages were local test builds. They were never published as releases, several are known to contain bugs that later versions fix, and offering them now would only waste your time. This page will not fake links for builds that were never released.</p>
<h2>Reading the history</h2>
<ul><li><a href="{GH}/blob/dev/STATUS.md">STATUS.md</a> — the version-by-version record, known limits included.</li>
<li><a href="{GH}/tree/dev/docs/screenshots">docs/screenshots</a> — proof screenshots per version, so you can watch the desktop change.</li>
<li><a href="{GH}/tree/dev/scripts">scripts/</a> — the screenshot and interaction gates each version had to pass.</li></ul>
<h2>Superseded releases</h2>
<p><strong>Markhor 0.1</strong> (17 December 2026) — the first tagged release, superseded the same day by <a href="downloads.html">0.1.1</a>. Its .deb named a dependency Ubuntu does not ship, so it was not installable there, and a fresh install could show black Dock corners and hidden widgets. It was never published as a GitHub Release download, so there is no package or checksum to link honestly; the source tag is <a href="{GH}/tree/v0.1">v0.1</a>. Do not install a 0.1 package if you have one.</p>
<p>When a future release is superseded, it will be listed here the same way, with its real release link and checksum where one exists.</p>"""))

# ---------- Blog ----------
page("blog.html","Blog","Notes from Markhor development, by NXTSDEV.",
 f'<div class="m-page">{h1("Blog","Written when there is something real to say.")}'
 f'<div class="card-grid md:grid-cols-2"><a class="card card-media card-link" href="blog-markhor-0-1-1.html">'
 f'<img src="assets/screenshots/lock-minimal.png" alt="Markhor Minimal lock screen, demo user Alex" class="w-full">'
 f'<div class="card-body"><p class="text-sm font-semibold text-msub dark:text-dsub">17 December 2026 · Release</p>'
 f'<h2 class="card-heading text-2xl font-bold tracking-tight">0.1.1 is the download; 0.1.2 is in development</h2>'
 f'<p class="card-text text-msub dark:text-dsub">A real server caught what the proofs missed, the fix shipped the same day, and the Minimal login screen got redesigned properly.</p></div></a>'
 f'<a class="card card-media card-link" href="blog-markhor-0-1.html">'
 f'<img src="assets/screenshots/desktop-light.png" alt="Markhor 0.1 desktop in light mode" class="w-full">'
 f'<div class="card-body"><p class="text-sm font-semibold text-msub dark:text-dsub">17 December 2026 · Release</p>'
 f'<h2 class="card-heading text-2xl font-bold tracking-tight">Markhor 0.1</h2>'
 f'<p class="card-text text-msub dark:text-dsub">The first tagged release of a hobby desktop: what it is, how it was made, what is still broken, and why that is stated on the front page.</p></div></a></div>'
 '<p class="block-top max-w-2xl leading-relaxed text-msub dark:text-dsub">Posts appear when a release or a real change deserves one — no schedule, no filler, no invented milestones. Day-to-day history lives in the repository, version by version, known limits included.</p></div>')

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
<p><strong>Update, same day:</strong> 0.1.1 fixes a packaging bug that made the 0.1 .deb not installable on Ubuntu, plus black Dock corners and hidden widgets on a fresh install — use 0.1.1. It is published as the <a href="{REL011}">v0.1.1 GitHub Release</a> — <a href="{DEB_URL}">the .deb</a>, <a href="{SUMS_URL}">SHA256SUMS-0.1.1</a> and <a href="{MANUAL_URL}">the manual PDF</a>. <a href="downloads.html">Download 0.1.1</a>, verify the checksum, and keep your previous session installed. Issues are welcome, and so are fixes — finding a bug and reporting it clearly is a real contribution.</p>"""))

page("blog-markhor-0-1-1.html","0.1.1 is the download; 0.1.2 is in development","Markhor 0.1.1 fixes the fresh-install bugs a real server caught in 0.1; 0.1.2 redesigns the Minimal login screens and is in development on dev.",
 wrap('<p class="text-sm font-semibold text-msub dark:text-dsub">17 December 2026 · Mahtab, NXTSDEV</p><div class="mt-2">'+h1("0.1.1 is the download; 0.1.2 is in development")+"</div>"+f"""
<p>0.1 went out, and then it was installed on a real Ubuntu server — which is where the bugs were. The .deb named a dependency (<code>libgobject-2.0-0</code>) that Ubuntu does not ship under that name, so it was not installable there at all. On older Xorg with the compositor off, the Dock showed black corners. Desktop widgets stayed hidden. Hundreds of tests and screenshot gates had passed; a fresh install on a machine that was not the build machine found all three in an afternoon.</p>
<h2>0.1.1 — use this one</h2>
<p><a href="{REL011}">Markhor 0.1.1</a> fixes those, and it is the published download: <a href="{DEB_URL}"><code>markhor_0.1.1_amd64.deb</code></a> ({SIZE}), <a href="{SUMS_URL}"><code>SHA256SUMS-0.1.1</code></a> and <a href="{MANUAL_URL}">the manual PDF</a>. SHA-256 <code>{SHA}</code>. If you have a 0.1 package, do not install it — the <a href="archives.html">archives page</a> says why in plain words.</p>
<p>The lesson is now a rule, not a memory: every release gets a fresh-install check on Debian and Ubuntu and an install on the test server before it is called done, and the website, README, manual and release notes are updated together or the release is not finished.</p>
<h2>0.1.2 — in development, not a download yet</h2>
<p>On <code>dev</code>: the Minimal and Left Minimal login screens redesigned — no heavy dark slab, one intentional column over a soft scrim, the clock travelling with the column, a frosted-glass password field with one accent hairline, and new real settings for column alignment, frosted glass and the quiet mark. The <a href="preview.html">preview page</a> login shots are from 0.1.2 and labelled as such, with the demo user Alex: proof screenshots now use a demo identity only, enforced by a gate.</p>
<p>Still true, and still on the front page: a hobby project, AI-assisted coding under human direction, errors expected, no warranty and no liability. <a href="downloads.html">Download 0.1.1</a>, verify the checksum, keep your previous session installed, and please report what breaks.</p>"""))

# ---------- Guides ----------
guides = [("file-text","The complete manual (PDF)","Getting started, instruction, operating, reference, and service and repair — one 41-page A4 PDF, no-liability notice included.","assets/markhor-manual.pdf"),
 ("zap","Install Markhor","The .deb, the checksum, picking the session, removing it cleanly.","guide-install.html"),
 ("palette","Customisation","Tokens, presets, the Theme Editor, Dock and login screen — live, no restart.","guide-customisation.html"),
 ("cpu","Development","Build from source, crate layout, IPC, plugins, and the proof gates.","guide-development.html"),
 ("users","Contributing","Issues, pull requests to dev, and the house rules that exist because breaking them shipped bugs.","contributing.html")]
page("guides.html","Guides","Install, customise, build and contribute to Markhor.",
 f'<div class="m-page">{h1("Guides","Short versions here; the full guides live in the repository and are linked from each page.")}'
 '<p class="block-top max-w-2xl leading-relaxed text-msub dark:text-dsub">New here? Read them in this order: <strong>install</strong> it beside your current desktop, spend an evening in it, then <strong>customise</strong> the tokens, and only then open the <strong>development</strong> guide. The manual PDF is the complete reference when a web page is not enough.</p>'
 f'<div class="card-grid sm:grid-cols-2">{"".join(card(*g) for g in guides)}</div></div>')

page("guide-install.html","Install guide","Install Markhor 0.1.1 on Debian or Ubuntu, verify it, and remove it cleanly if it is not for you.",
 wrap(h1("Install Markhor")+f"""
<h2>Before you start</h2>
<p>Debian or Ubuntu, amd64, an X11-capable display manager, and your current desktop left exactly where it is. Markhor installs as an additional session; it does not replace anything.</p>
<h2>1. Download and verify</h2>
<p>Download <a href="{DEB_URL}"><code>markhor_0.1.1_amd64.deb</code></a> from the <a href="{REL011}">v0.1.1 GitHub Release</a>, together with <a href="{SUMS_URL}"><code>SHA256SUMS-0.1.1</code></a> and, if you want it, <a href="{MANUAL_URL}">the manual PDF</a>. Do not use a 0.1 package: its dependency bug made it not installable on Ubuntu. The package SHA-256 — <code>{SHA}</code> — is also printed on the <a href="downloads.html">downloads page</a>; check yours against it, and do not install a file whose checksum differs.</p>
<pre><code>sha256sum -c SHA256SUMS-0.1.1   # or: sha256sum markhor_0.1.1_amd64.deb</code></pre>
<h2>2. Install</h2>
<pre><code>sudo apt install ./markhor_0.1.1_amd64.deb</code></pre>
<p>Use <code>apt</code>, not plain <code>dpkg -i</code>: apt pulls the dependencies (fonts-inter, libpam, cairo/pango, librsvg2-bin, x11-xserver-utils).</p>
<h2>3. Log in</h2>
<p>Log out, open your display manager's session menu, and pick <strong>Markhor</strong>. From a TTY, <code>markhor</code> starts the supervisor. The screen before login still belongs to your display manager — Markhor has no greeter of its own yet.</p>
<h2>Your first login</h2>
<p>The supervisor starts the components in <code>~/.config/markhor/session.toml</code> — or the built-in default set — and restarts any that crash, so one component failing should not take the session with it. A short tour worth doing in order:</p>
<ul><li><strong>Menu bar:</strong> the Markhor menu, the focused app's real menus, Control Hub and Moonlight buttons, and the clock — click it for Notice Center.</li>
<li><strong>Dock:</strong> pinned and running apps with indicator dots, magnification on hover, Trash at the end. Drag its top edge to resize it; the size is remembered.</li>
<li><strong>Windows:</strong> traffic lights, drag any edge or corner to resize, double-click a titlebar to zoom, drag a maximised titlebar to un-maximise.</li>
<li><strong>Finding things:</strong> Markpad for the app grid, Moonlight for search and arithmetic, Mission Deck on <strong>F3</strong> for every window, <strong>Ctrl+arrow</strong> to switch Places.</li>
<li><strong>Settings:</strong> appearance, wallpaper, Dock, network, sound, displays, keyboard, privacy, lock screen and more — every control real, multi-value fields behind a preview with Apply and Cancel.</li></ul>
<p>Lock the screen once while you still remember the way back: it verifies your real password through PAM.</p>
<h2>If something looks wrong</h2>
<ul><li>Remote or virtual session? The compositor-off path is supported; <code>comp_mode</code> in <code>~/.config/markhor/wm.toml</code> takes <code>auto</code>, <code>on</code> or <code>off</code> and applies at next login.</li>
<li>Check whether it also happens with default config: rename <code>~/.config/markhor</code> aside, test, put it back. Never delete it.</li>
<li>Then <a href="{GH}/issues">open an issue</a> with your version, distro, compositor state and a screenshot.</li></ul>
<p>Two more things worth knowing before you file a report. If the Markhor authentication agent cannot register with polkit, the session falls back to <code>lxpolkit</code> and says so in the session log — administrator prompts still work, they just do not look like Markhor. And if tmux is not installed, the Terminal opens as a single pane instead of a split-capable one; <code>markhor-terminal --plain</code> forces that mode deliberately.</p>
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
<h2>Wallpaper, properly</h2>
<p>Settings, Wallpaper shows a desktop preview at your screen's exact aspect ratio and offers <strong>Fill, Fit, Stretch, Centre and Tile</strong>, All Places or This Place scope, Recents, the built-in Aurora Light/Dark pair, your own PNG, JPEG or WebP photos, and solid colours or gradients. The Aurora pair swaps with appearance; a custom wallpaper never gets replaced just because you switched to dark. Desktop, lock screen and screen saver all read the same <code>wallpapers.toml</code>, and changes repaint live. One wallpaper covers the whole display for now: per-display wallpapers and Span need a multi-display model Markhor does not have yet, and the page says so rather than offering a toggle that lies.</p>
<h2>Recipes</h2>
<p>Small, complete examples from the repository guide. Save the file and watch the desktop repaint.</p>
<h3>Compact — more on screen</h3>
<pre><code># ~/.config/markhor/metrics.toml
font_size = 10.0
list_row_height = 24
spacing_md = 8
spacing_lg = 12
panel_height = 24
dock_icon_size = 40</code></pre>
<h3>Large text and accessibility</h3>
<pre><code># ~/.config/markhor/metrics.toml
font_size = 16.0
list_row_height = 40
row_padding_x = 14
reduce_transparency = true
increase_contrast = true</code></pre>
<p>Settings, Accessibility writes the same tokens, if you would rather not edit files.</p>
<h3>Square and flat</h3>
<pre><code># ~/.config/markhor/metrics.toml
window_radius = 4.0
card_radius = 4.0
dock_radius = 8.0
shadow_alpha = 0.15
translucency_alpha = 1.0</code></pre>
<p>And the simplest recipe of all: <strong>copy <code>~/.config/markhor/</code></strong>. That directory is your customisation, and copying it back restores it exactly.</p>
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
<h2>Traps that have already bitten us</h2>
<ul><li><strong>ARGB windows:</strong> any depth-32 <code>CreateWindow</code> must set <code>border_pixel(0)</code>, or the server asynchronously rejects it with BadMatch and the window simply never exists.</li>
<li><strong>Compositor pixmaps:</strong> on Xvfb a window's backing pixmap can be replaced after the map and draw burst, so the compositor re-names pixmaps on every paint instead of caching pictures. Do not optimise that away without re-running the repaint proofs.</li>
<li><strong>Hard-coded visuals:</strong> sizes, colours and fonts come from tokens, and an audit script guards it. A number typed into a component is a bug even when it looks right.</li>
<li><strong>Honest probes:</strong> a Settings or Control Hub tile exists only when the probe says the hardware is there; otherwise show the unavailable reason. Never fake a toggle.</li>
<li><strong>Stale binaries:</strong> <code>cargo test</code> does not rebuild binary targets. Build explicitly before you run the thing you just fixed.</li></ul>
<h2>A sensible first change</h2>
<p>Pick a token, not a subsystem. Add or adjust a metric, document it, run the nearest proof scripts and look at the screenshots they produce at default text, large text and a narrow window. That one loop — token, proof, screenshot, honest limit written down — is how almost everything in Markhor was built, and it is the fastest way to learn where things live.</p>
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
<h2>Contributing without writing Rust</h2>
<ul><li><strong>Test on real hardware.</strong> Brightness keys, Bluetooth, printers, battery, unusual displays — a clear report from a machine Markhor has never met is worth more than a feature.</li>
<li><strong>Share a theme.</strong> A preset is a TOML file, not a package. If it stays readable in light and dark, it is a candidate for the shipped examples.</li>
<li><strong>Fix the documentation.</strong> If a guide made you guess, the guide is wrong. Say where you got stuck.</li>
<li><strong>Screenshot the defect.</strong> Spacing, clipping and contrast arguments end quickly when there is a picture with the version and text size noted.</li></ul>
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
<div class="card-grid sm:grid-cols-3">
{card("sparkles","Star it","A star on GitHub is how other people find a small project.",GH)}
{card("monitor","Test it","Real hardware and other distros are exactly what 0.1.1 has not seen enough of.","guide-install.html")}
{card("users","Fix something","Issues, themes, docs and code, all to the dev branch.","contributing.html")}
</div>
<h2>What support would actually buy</h2>
<p>Not salaries and not a roadmap. The realistic list for a project this size is test hardware Markhor has never met — laptops with brightness keys, Bluetooth and printers attached — plus the ordinary costs of keeping builds and downloads available. That is stated now, before any link exists, so that if one appears you already know what it is for. No feature will ever be held back for donors: the licence makes that impossible anyway.</p>
<h2>Why no links yet</h2>
<p>Markhor is a hobby project by one person, and 0.1 shipped in December 2026. Taking money before there is a proper, verified channel for it would be the wrong order. This page is structured so the links can be added the day they exist.</p>
<p>Markhor is free software and stays that way either way: GPL-3.0-or-later, no paid edition, nothing held back.</p>"""))

QA = [
 ("Where do I download it?",f"Markhor 0.1.1 is published as the <a class=\"underline\" href=\"{REL011}\">v0.1.1 GitHub Release</a>: <a class=\"underline\" href=\"{DEB_URL}\">markhor_0.1.1_amd64.deb</a> ({SIZE}), <a class=\"underline\" href=\"{SUMS_URL}\">SHA256SUMS-0.1.1</a> and <a class=\"underline\" href=\"{MANUAL_URL}\">markhor-manual.pdf</a>. Verify the SHA-256 (<code class=\"break-all\">{SHA}</code>) before installing — the <a class=\"underline\" href=\"downloads.html\">downloads page</a> has the requirements and the no-warranty notice. Do not use a 0.1 package."),
 ("Is it stable?","No — 0.1 was the first tagged release of a hobby project and 0.1.1 is a same-day fix release. It is usable and heavily proof-tested, with hundreds of unit tests and scripted screenshot gates, but expect rough edges and bugs the proofs did not catch. Keep your previous session installed."),
 ("Does it support Wayland?","No. Markhor is an X11 session with its own window manager and compositor. It does not replace a Wayland compositor, and no Wayland session is promised."),
 ("Which distros?","The .deb targets Debian and Ubuntu, amd64, and that is where testing has mainly happened — including compositor-off remote sessions. You can build from source elsewhere; expect to find bugs, and please report them."),
 ("Is there a Markhor operating system?","Not yet, and not on this site. This is the desktop. A separate Markhor OS is planned for later and will have its own site when there is something real to show; there is no ISO to download today."),
 ("Is this affiliated with Apple?","No. Markhor is an independent open-source project by NXTSDEV, not affiliated with, endorsed by, or sponsored by Apple Inc. It is macOS-inspired and contains no Apple code, artwork, fonts or assets. Its name, logo and feature names are its own."),
 ("Was it written by AI?","Partly, and stated plainly. AI-assisted coding, human-directed by Mahtab: design decisions, testing, screenshots sent back for fixes, and the final say are human; a lot of the code is written with AI assistance, then built, tested and proof-gated. You can run the tests and proofs yourself."),
 ("Will it replace my current desktop?","No. It installs as an extra session in your display manager. Your existing desktop stays installed and selectable, and removing Markhor leaves your configuration alone."),
 ("Why does the login screen still look like LightDM?","Markhor ships no display-manager greeter yet. The customisable login screen is its PAM lock screen; opt-in greeter styling files ship in /usr/share/markhor/greeter, never auto-applied."),
 ("Can I change how it looks?","Almost everything. Colours, radii, spacing, row heights, durations, Dock behaviour, hot corners and the lock screen are live-reloaded TOML tokens, with a Theme Editor in Settings. See the customisation guide."),
 ("Does it work in a remote or virtual session?","Yes, and that path is tested on purpose. Compositor-off rendering — as in RDP or Xvfb sessions — is a first-class configuration with its own proof screenshots, not a degraded fallback. comp_mode in ~/.config/markhor/wm.toml takes auto, on or off."),
 ("What happens if a component crashes?","The session supervisor restarts it. Markhor is many small processes rather than one monolith, and plugins get the same supervision. That is not a promise that nothing can go wrong — it is a first release — but one component failing should not end your session."),
 ("Where is my configuration, and can I back it up?","Plain TOML in ~/.config/markhor/, created on first write, with data in ~/.local/share/markhor/. Copying the config directory is a complete backup of your customisation, and removing the package leaves both alone."),
 ("Can I use my own apps?","Yes. Markhor is a session, not a walled garden: your existing X11 applications run in it, the Markhor Store installs from apt through PackageKit, and GTK3 choosers, Qt apps and ScreenCast get theme and portal integration — honestly, not a fully Markhor-drawn surface yet."),
 ("How much does it cost?","Nothing. GPL-3.0-or-later, no paid edition. Donation links are not set up yet."),
]
page("faq.html","FAQ","Is Markhor stable, does it do Wayland, is there an OS, was it AI-assisted — answered honestly.",
 f'<div class="m-page">{h1("Questions","Short answers, including the ones that are no.")}<div class="card-grid">'
 + "".join(f'<details class="card"><summary class="cursor-pointer font-semibold">{q}</summary><p class="card-lead text-msub dark:text-dsub">{a}</p></details>' for q,a in QA)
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
<h2>What NXTSDEV is, and is not</h2>
<p>A name for one person's work, not a company with a support desk. There are no employees, no investors, no telemetry, no account to create and nothing to sell you. Markhor exists because its author wanted this desktop to exist, it is GPL-3.0-or-later so it can outlive his interest in it, and the known limits are published because a hobby project that hides them wastes other people's evenings.</p>
<p>If that sounds small, it is — deliberately. Small, honest and finished in numbered steps beats a roadmap of promises.</p>
<h2>Find the project</h2>
<ul><li><a href="{GH}">github.com/mahtab2003/Markhor</a> — branch <code>dev</code></li>
<li><a href="{GH}/issues">Issues</a> — bug reports welcome</li>
<li><a href="contributing.html">Contributing</a> — how to help</li></ul>
<p>No user counts, download figures or testimonials are claimed here, because there are none to claim yet. 0.1 is where it starts.</p>"""))

page("404.html","Page not found","That page is not here.",
 f'<div class="m-page text-center"><img src="assets/logo/markhor-circle.svg" alt="" class="mx-auto h-24 w-24 dark:hidden"><img src="assets/logo/markhor-circle-white.svg" alt="" class="mx-auto hidden h-24 w-24 dark:block">'
 f'<h1 class="mt-6 text-4xl font-bold tracking-tight">This Place is empty.</h1><p class="mt-3 text-msub dark:text-dsub">That page does not exist — or does not exist yet.</p>'
 f'<div class="mt-8 flex flex-wrap justify-center gap-3"><a class="{BTN}" href="index.html">Home</a><a class="{BTN2}" href="downloads.html">Downloads</a></div></div>')
print("built")
