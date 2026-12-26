#!/usr/bin/env python3
"""Markhor desktop website builder. Plain HTML out, in the repo root
(so GitHub Pages can serve the branch root directly). No server, no JS framework.
Run: python3 build.py && ./node_modules/.bin/tailwindcss -i src/input.css -o assets/site.css --minify
(or: npm run build)"""
import pathlib, re
R = pathlib.Path(__file__).parent
GH = "https://github.com/mahtab2003/Markhor"
REL = GH + "/releases"
REL0141 = GH + "/releases/tag/v0.1.4.1"  # 0.1.4.1, 2026-12-24, perf + Player
DL0141 = GH + "/releases/download/v0.1.4.1"
DEB_URL = DL0141 + "/markhor_0.1.4.1_amd64.deb"
SUMS_URL = DL0141 + "/SHA256SUMS-0.1.4.1"
MANUAL_URL = "assets/markhor-manual.pdf"  # 47-page PDF, Markhor 0.1.4.1
SHA = "dad0b23ee540e41dcd7895a8308a54622330bf1af618a85dbbd3fcc92cbcdb5d"  # markhor_0.1.4.1_amd64.deb
SIZE = "23,735,166 bytes (22.6 MiB)"
ARCHES = [  # (arch, machines, size, sha256)
 ("amd64","64-bit PCs",SIZE,SHA),
 ("arm64","Raspberry Pi 3/4/5/Zero 2 W (64-bit OS)","22,831,398 bytes (21.8 MiB)","76099b11ed4b10bd2df67c698ca75f386a98bbe399bdf47397176f786bad7ff2"),
 ("armhf","Raspberry Pi 2/3/4/5 (32-bit OS)","20,185,104 bytes (19.3 MiB)","7b671e911644f67fde2bc9e2b5a3bb5e7453c7b7fc26ad9196f30951e8315ab0"),
 ("i386","32-bit PCs (i686+)","26,069,582 bytes (24.9 MiB)","9d825727574960bff4d2e7b0f8c83375ea1e95d5d4f05c94518542c175ce6558")]
# superseded 0.1.4, kept for releases/archives history
REL014 = GH + "/releases/tag/v0.1.4"
DL014 = GH + "/releases/download/v0.1.4"
DEB014 = DL014 + "/markhor_0.1.4_amd64.deb"
SUMS014 = DL014 + "/SHA256SUMS-0.1.4"
SHA014 = "a3d42f42636cb9781ff237976b05287a4de3db57479a0b5b771581c59e24862a"
SIZE014 = "28,946,586 bytes (27.6 MiB)"
# superseded 0.1.1, kept for releases/archives history
REL011 = GH + "/releases/tag/v0.1.1"
DL011 = GH + "/releases/download/v0.1.1"
DEB011 = DL011 + "/markhor_0.1.1_amd64.deb"
SUMS011 = DL011 + "/SHA256SUMS-0.1.1"
SHA011 = "92d43fcc4d111d862dc341fec3aa88afcccd62d66d9dbc5e21339889efe20fa9"
SIZE011 = "25,029,046 bytes (23.9 MiB)"

MANUAL = "assets/markhor-manual.pdf"  # 47 pages, Markhor 0.1.4.1
LEGAL = '<div class="card card-flow block-top text-sm leading-relaxed"><p class="font-bold">No warranty. No liability.</p><p class="mt-3"><strong>Markhor is a hobby project</strong>, developed with AI-assisted coding under human\ndirection by Mehtab Hassan (NXTSDEV). <strong>Errors and issues are expected.</strong> It is a first\nrelease, not a stable or commercially supported product, and no support, maintenance or fitness for\nany particular purpose is promised.</p>\n<p class="mt-3">Markhor, this manual and the Markhor website are provided <strong>“AS IS”, without warranty of any\nkind, express or implied</strong> — including, but not limited to, any implied warranties of\nmerchantability, fitness for a particular purpose, title or non-infringement. The entire risk as to\nthe quality and performance of the software is with you.</p>\n<p class="mt-3"><strong>NXTSDEV, Mehtab Hassan and the contributors retain no liability whatsoever for damages of\nany sort arising from the use, installation, inability to use, or misuse of Markhor</strong> — including\ndata loss or corruption, system or hardware damage, loss of profits or any other financial loss,\nbusiness interruption, loss of goodwill, and any indirect, incidental, special, exemplary or\nconsequential damages — <strong>even if advised of the possibility of such damages</strong>. If the\nsoftware proves defective, you assume the entire cost of any servicing, repair or correction.</p>\n<p class="mt-3"><strong>Use it entirely at your own risk. Back up your data before installing</strong>, keep your\nexisting desktop session installed, and try Markhor in a virtual machine or a second session first if\nthe machine matters to you.</p>\n<p class="mt-3">This notice is aligned with <strong>sections 15 (Disclaimer of Warranty) and 16 (Limitation of\nLiability) of the GNU General Public License, version 3</strong>, under which Markhor is licensed\n(GPL-3.0-or-later). The full licence text is in the repository. Where applicable law does not allow a\nlimitation of liability in full, liability is limited to the greatest extent that law permits.</p></div>'
MANUAL_BLURB = """<h2>The complete manual (PDF)</h2>
<p>One document, five books: <strong>Getting Started Guide, Instruction Manual and Guide, Operating Instructions, Reference Manual</strong> (every configuration file, all 232 metric tokens, <code>markhorctl</code>) and <strong>Service and Repair Manual</strong> — plus the licence and the no-liability terms. 47 pages, A4, for Markhor 0.1.4.1 (multi-arch / Raspberry Pi, Highlands, Player integrated window, performance).</p>
<p><a href="assets/markhor-manual.pdf"><strong>Download markhor-manual.pdf</strong></a> (2.7 MB). Read the notice on page 3 before installing.</p>"""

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

# ---------- SEO ----------
# Canonical/OG URLs are the ONLY absolute site URLs (search engines and
# social cards require them); every href/src in the pages stays relative,
# so the site works at /markhor-website/ and at the custom-domain root.
# No ratings, reviews, download counts or prices beyond free: none exist.
import json as _json, html as _html
SITE = "https://markhor.nxtsdev.com"  # intended custom domain (DNS pending 2026-12-17)
PAGES = []
ORG = {"@type":"Organization","@id":SITE+"/#nxtsdev","name":"NXTSDEV",
 "url":SITE+"/about.html","logo":{"@type":"ImageObject","url":SITE+"/assets/logo/markhor-circle-512.png"},
 "sameAs":[GH]}
PERSON = {"@type":"Person","name":"Mehtab Hassan","worksFor":{"@id":SITE+"/#nxtsdev"}}
def _plain(h): return re.sub(r"\s+"," ",_html.unescape(re.sub(r"<[^>]+>"," ",h))).strip()
def _app():
    return {"@type":"SoftwareApplication","@id":SITE+"/#markhor","name":"Markhor",
     "description":"A macOS-inspired desktop environment for Linux (X11), written in Rust. A hobby project by NXTSDEV, AI-assisted coding under human direction.",
     "applicationCategory":"Desktop Environment","operatingSystem":"Linux (X11); Debian, Ubuntu",
     "softwareVersion":"0.1.4.1","datePublished":"2026-12-24","inLanguage":"en",
     "downloadUrl":DEB_URL,"installUrl":SITE+"/downloads.html","fileSize":"23,735,166 bytes",
     "license":"https://www.gnu.org/licenses/gpl-3.0.html","isAccessibleForFree":True,
     "offers":{"@type":"Offer","price":"0","priceCurrency":"USD","availability":"https://schema.org/InStock"},
     "author":PERSON,"publisher":{"@id":SITE+"/#nxtsdev"},"url":SITE+"/",
     "image":SITE+"/assets/og-image.png","screenshot":SITE+"/assets/screenshots/desktop-light.png",
     "softwareHelp":SITE+"/guides.html","releaseNotes":SITE+"/releases.html"}
def _source():
    return {"@type":"SoftwareSourceCode","name":"Markhor source code","codeRepository":GH,
     "programmingLanguage":"Rust","runtimePlatform":"Linux (X11)",
     "license":"https://www.gnu.org/licenses/gpl-3.0.html","author":PERSON,
     "targetProduct":{"@id":SITE+"/#markhor"}}
def seo_head(slug, title, desc, kind="page", post=None, qa=None):
    url = SITE + "/" + ("" if slug=="index.html" else slug)
    tag = {
      "index.html":"Markhor — macOS-inspired Rust desktop for Linux (X11)",
      "downloads.html":"Download Markhor 0.1.4.1 — .deb for amd64, arm64, armhf, i386",
      "preview.html":"Markhor screenshots — desktop, apps, Settings, login",
      "releases.html":"Markhor releases — 0.1.4.1, 0.1.4, 0.1.1, 0.1",
      "blog.html":"Markhor blog — releases, design rules, honest limits",
      "guides.html":"Markhor guides — install, customise, develop",
      "guide-install.html":"Install Markhor on Debian or Ubuntu — guide",
      "guide-customisation.html":"Customise Markhor — tokens, themes, Dock, login",
      "guide-development.html":"Build Markhor from source — Rust development guide",
      "faq.html":"Markhor FAQ — Wayland, stability, AI-assisted coding",
      "archives.html":"Markhor archives — the 0.0.x development history",
      "about.html":"About NXTSDEV — who makes Markhor",
      "donate.html":"Support Markhor — what actually helps",
      "contributing.html":"Contributing to Markhor — issues, themes, code",
      "licence.html":"Markhor licence and credits — GPL-3.0-or-later",
     }.get(slug, f"{title} — Markhor")
    e = lambda x: _html.escape(x, quote=True)
    crumbs = [("Home", SITE+"/")]
    if kind=="blog": crumbs.append(("Blog", SITE+"/blog.html"))
    if slug!="index.html": crumbs.append((title, url))
    graph = [ORG,
      {"@type":"WebSite","@id":SITE+"/#website","url":SITE+"/","name":"Markhor",
       "description":"Markhor, a macOS-inspired desktop environment for Linux (X11), written in Rust, by NXTSDEV.",
       "inLanguage":"en","publisher":{"@id":SITE+"/#nxtsdev"}},
      {"@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(crumbs)]}]
    if kind=="blog" and post:
        graph.append({"@type":"BlogPosting","headline":title,"description":desc,"url":url,
         "mainEntityOfPage":{"@type":"WebPage","@id":url},"datePublished":post["date"],
         "dateModified":post["date"],"author":PERSON,"publisher":{"@id":SITE+"/#nxtsdev"},
         "image":SITE+"/assets/screenshots/"+post["img"],"articleSection":post["cat"],
         "wordCount":post["words"],"inLanguage":"en","isPartOf":{"@id":SITE+"/#website"},
         "about":{"@id":SITE+"/#markhor"}})
    else:
        graph.append({"@type":"WebPage","@id":url,"url":url,"name":tag,"description":desc,
         "inLanguage":"en","isPartOf":{"@id":SITE+"/#website"},
         "primaryImageOfPage":SITE+"/assets/og-image.png"})
    if slug in ("index.html","downloads.html","releases.html","preview.html"): graph.append(_app())
    if slug in ("index.html","guide-development.html","contributing.html"): graph.append(_source())
    if slug=="index.html":
        graph.append({"@type":"VideoObject","@id":SITE+"/#elements-video",
         "name":"Markhor Desktop — Elements",
         "description":"An 85-second animated tour of the Markhor design system: tokens, the glass Dock, Settings, wallpapers and apps. Motion graphics rendered from the desktop's real tokens, logo, icons and wallpapers, with burned-in captions; not a live screen recording.",
         "thumbnailUrl":SITE+"/assets/markhor-elements-poster.jpg",
         "contentUrl":SITE+"/assets/markhor-elements-720p.mp4",
         "uploadDate":"2026-12-17","duration":"PT1M25S","width":1280,"height":720,
         "inLanguage":"en","isAccessibleForFree":True,
         "license":"https://www.gnu.org/licenses/gpl-3.0.html",
         "publisher":{"@id":SITE+"/#nxtsdev"},"about":{"@id":SITE+"/#markhor"}})
    if kind=="faq" and qa:
        graph.append({"@type":"FAQPage","mainEntity":[
          {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":_plain(a)}} for q,a in qa]})
    ld = _json.dumps({"@context":"https://schema.org","@graph":graph}, ensure_ascii=False, separators=(",",":"))
    robots = "noindex, follow" if slug=="404.html" else "index, follow, max-image-preview:large"
    art = (f'<meta property="article:published_time" content="{post["date"]}">'
           f'<meta property="article:modified_time" content="{post["date"]}">'
           '<meta property="article:author" content="Mehtab Hassan">'
           f'<meta property="article:section" content="{e(post["cat"])}">') if kind=="blog" and post else ""
    return f'''<title>{e(tag)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="{robots}"><meta name="author" content="Mehtab Hassan (NXTSDEV)">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#f5f5f7">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#1e1e1e">
<meta name="color-scheme" content="light dark">
<meta property="og:type" content="{'article' if kind=='blog' else 'website'}"><meta property="og:site_name" content="Markhor">
<meta property="og:locale" content="en_GB"><meta property="og:url" content="{url}">
<meta property="og:title" content="{e(tag)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/assets/og-image.png"><meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630"><meta property="og:image:alt" content="The Markhor desktop in light mode, with menu bar and widgets">
{art}<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(tag)}"><meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}/assets/og-image.png"><meta name="twitter:image:alt" content="The Markhor desktop in light mode">
<link rel="icon" href="assets/logo/markhor-circle.svg" type="image/svg+xml">
<link rel="icon" href="favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<script type="application/ld+json">{ld}</script>'''

def make_assets():
    """OG image (1200x630, from the current desktop-light capture + logo),
    favicons, manifest, sitemap, robots. Re-run on every build, so a
    re-captured desktop-light.png flows into the OG card automatically."""
    try:
        from PIL import Image, ImageDraw, ImageFont
        src = Image.open(R/"assets/screenshots/desktop-light.png").convert("RGB")
        s = max(1200/src.width, 630/src.height)
        im = src.resize((round(src.width*s), round(src.height*s)), Image.LANCZOS)
        x = (im.width-1200)//2; top = im.crop((x, 0, x+1200, 480))
        im = Image.new("RGB",(1200,630),(29,29,31)); im.paste(top,(0,0))
        
        d = ImageDraw.Draw(im)
        def font(n,bold=True):
            for p in (f"/usr/share/fonts/opentype/inter/Inter-{'Bold' if bold else 'Regular'}.otf",
                      "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
                try: return ImageFont.truetype(p,n)
                except OSError: pass
            return ImageFont.load_default()
        logo = Image.open(R/"assets/logo/markhor-circle-512.png").convert("RGBA").resize((104,104), Image.LANCZOS)
        disc = Image.new("RGBA",(112,112),(0,0,0,0))
        ImageDraw.Draw(disc).ellipse((0,0,111,111), fill=(245,245,247,255))
        im.paste(disc,(44,499),disc); im.paste(logo,(48,503),logo)
        d.text((184,512),"Markhor",font=font(52),fill=(245,245,247))
        d.text((186,574),"A familiar desktop, built from scratch in Rust.  Linux (X11)  ·  GPL-3.0",
               font=font(25,False),fill=(209,209,214))
        im.save(R/"assets/og-image.png", optimize=True)
        lg = Image.open(R/"assets/logo/markhor-circle-512.png").convert("RGBA")
        for name,n in (("assets/apple-touch-icon.png",180),("assets/icon-192.png",192),("assets/icon-512.png",512)):
            bg = Image.new("RGBA",(n,n),(245,245,247,255)); r=lg.resize((n,n),Image.LANCZOS)
            bg.paste(r,(0,0),r); bg.save(R/name, optimize=True)
        lg.save(R/"favicon.ico", sizes=[(16,16),(32,32),(48,48)])
    except Exception as ex:  # never fail the site build for a card image
        print("og/favicon generation skipped:", ex)
    (R/"site.webmanifest").write_text(_json.dumps({
      "name":"Markhor","short_name":"Markhor","start_url":".","scope":".","display":"standalone",
      "background_color":"#f5f5f7","theme_color":"#f5f5f7","lang":"en",
      "description":"A macOS-inspired desktop environment for Linux (X11), written in Rust.",
      "icons":[{"src":"assets/icon-192.png","sizes":"192x192","type":"image/png"},
               {"src":"assets/icon-512.png","sizes":"512x512","type":"image/png"},
               {"src":"assets/logo/markhor-circle.svg","sizes":"any","type":"image/svg+xml"}]}, indent=1)+"\n")
    urls = "".join(f"  <url><loc>{SITE}/{'' if s=='index.html' else s}</loc>"
      + f"<lastmod>2026-12-24</lastmod><changefreq>{'weekly' if s in ('index.html','blog.html','releases.html','downloads.html') else 'monthly'}</changefreq>"
      + f"<priority>{'1.0' if s=='index.html' else '0.8' if s in ('downloads.html','preview.html','blog.html') else '0.6'}</priority></url>\n"
      for s in PAGES if s!="404.html")
    (R/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+urls+"</urlset>\n")
    (R/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")


def page(slug, title, desc, body, kind="page", post=None, qa=None):
    PAGES.append(slug)
    base = ""  # all paths relative: works at /markhor-website/ and at a custom-domain root
    nav = "".join(f'<a class="rounded-full px-3 py-1.5 text-sm font-medium hover:bg-black/5 dark:hover:bg-white/10 {"text-maccent dark:text-daccent" if u==slug else ""}" href="{u}">{t}</a>' for t,u in NAV)
    DRAWER = [("Preview","preview.html","image"),("Downloads","downloads.html","zap"),("Releases","releases.html","check"),
     ("Guides","guides.html","file-text"),("Blog","blog.html","globe"),("FAQ","faq.html","search"),
     ("Donate","donate.html","sparkles"),("Archives","archives.html","folder"),
     ("Contributing","contributing.html","users"),("About NXTSDEV","about.html","monitor")]
    mnav = "".join(f'<a class="drawer-link" href="{u}"{" aria-current=\"page\"" if u==slug else ""}>{t}</a>' for t,u,i in DRAWER)
    foot = "".join(f'<nav aria-label="{h}"><h2 class="text-sm font-semibold">{h}</h2><ul class="mt-3 space-y-2 text-sm text-msub dark:text-dsub">' +
        "".join(f'<li><a class="hover:underline" href="{u}">{t}</a></li>' for t,u in ls) + "</ul></nav>" for h,ls in FOOT)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
{base}<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{seo_head(slug,title,desc,kind,post,qa)}
<link rel="stylesheet" href="assets/site.css">
<script>try{{var t=localStorage.getItem('markhor-theme');if(t==='dark'||(!t&&matchMedia('(prefers-color-scheme: dark)').matches))document.documentElement.classList.add('dark')}}catch(e){{}}</script>
</head>
<body class="bg-mbg text-mtext antialiased dark:bg-dbg dark:text-dtext">
<a href="#main" class="sr-only focus:not-sr-only focus:absolute focus:z-50 focus:bg-msurface focus:p-3 dark:focus:bg-dsurface">Skip to content</a>
<header class="glass sticky top-0 z-40 border-b border-mborder/70 dark:border-dborder/70">
<div class="m-gutter mx-auto flex h-14 m-shell items-center gap-2">
<a href="index.html" class="flex shrink-0 items-center gap-2.5 font-bold tracking-tight">
<img src="assets/logo/markhor-circle.svg" alt="" class="h-8 w-8 dark:hidden"><img src="assets/logo/markhor-circle-white.svg" alt="" class="hidden h-8 w-8 dark:block">
<span>Markhor</span><span class="hidden rounded-full bg-black/5 px-2 py-0.5 text-xs font-semibold text-msub dark:bg-white/10 dark:text-dsub sm:inline">0.1.4.1</span></a>
<nav class="ml-auto hidden items-center lg:flex" aria-label="Main">{nav}
<a class="ml-2 rounded-full bg-maccent px-4 py-1.5 text-sm font-semibold text-white hover:brightness-110 dark:bg-daccent" href="{GH}">GitHub</a></nav>
<div class="ml-auto flex items-center gap-1 lg:ml-2">
<button id="theme" type="button" aria-label="Toggle light or dark theme" class="rounded-full p-2 hover:bg-black/5 dark:hover:bg-white/10"><span class="dark:hidden">{icon('moon')}</span><span class="hidden dark:inline">{icon('sun')}</span></button>
<button id="menu" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="drawer" aria-haspopup="dialog" class="rounded-full p-2 hover:bg-black/5 dark:hover:bg-white/10 lg:hidden"><svg class="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
</div></div>
</header>
<div id="drawer-backdrop" class="drawer-backdrop" aria-hidden="true"></div>
<aside id="drawer" class="drawer" role="dialog" aria-modal="true" aria-label="Menu" aria-hidden="true">
<div class="drawer-head">Menu
<button id="drawer-close" type="button" aria-label="Close menu" class="drawer-close"><svg class="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
</div>
<nav aria-label="Menu">{mnav}<a class="drawer-link" href="{GH}">GitHub</a></nav>
</aside>
<main id="main">{body}</main>
<footer class="border-t border-mborder dark:border-dborder">
<div class="m-page grid m-shell gap-8 sm:grid-cols-2 lg:grid-cols-5">
<div><div class="flex items-center gap-2.5 font-bold"><img src="assets/logo/markhor-circle.svg" alt="" class="h-8 w-8 dark:hidden"><img src="assets/logo/markhor-circle-white.svg" alt="" class="hidden h-8 w-8 dark:block">Markhor</div>
<p class="mt-3 text-sm leading-relaxed text-msub dark:text-dsub">A macOS-inspired desktop environment for Linux (X11), written in Rust. By NXTSDEV.</p></div>
{foot}</div>
<div class="m-gutter mx-auto m-shell space-y-2 border-t border-mborder py-6 text-xs leading-relaxed text-msub dark:border-dborder dark:text-dsub">
<p>Markhor is free software under the GPL-3.0-or-later. This website is GPL-3.0. UI icons: Lucide (ISC). See <a class="underline" href="licence.html">licence and credits</a>.</p>
<p><strong>No warranty, no liability.</strong> Markhor is a hobby project, provided “AS IS” without warranty of any kind. NXTSDEV, Mehtab Hassan and the contributors retain no liability for any damages of any sort — including data loss, system or hardware damage and financial loss — even if advised of the possibility. Use it entirely at your own risk and back up your data first. <a class="underline" href="licence.html">Full notice</a> · <a class="underline" href="assets/markhor-manual.pdf">Manual (PDF)</a></p>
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

def chips(*items): return '<div class="chip-row">'+"".join(f'<span class="chip">{x}</span>' for x in items)+"</div>"
def stats(*items):
    return ('<div class="card-grid grid-cols-2 lg:grid-cols-4">'+"".join(
      f'<div class="card"><p class="stat-num">{n}</p><p class="card-text text-sm text-msub dark:text-dsub">{d}</p></div>'
      for n,d in items)+"</div>")
def bullets(*items, cls="card-list text-sm leading-relaxed text-msub dark:text-dsub"):
    return f'<ul class="{cls}">'+"".join(f"<li>{x}</li>" for x in items)+"</ul>"
def ticks(*items):
    return '<ul class="card-list text-sm leading-relaxed text-msub dark:text-dsub" style="list-style:none;padding-left:0">'+"".join(
      f'<li class="flex gap-2"><span class="mt-0.5 shrink-0 text-maccent dark:text-daccent">{icon("check","h-4 w-4")}</span><span>{x}</span></li>' for x in items)+"</ul>"

FEATURES = [
 ("folder","Minder","Files: tabs, four views, tags, smart folders, Quick Peek, Trash."),
 ("search","Moonlight","Search apps, files, notes and contacts. Calculator and units built in."),
 ("layout-grid","Mission Deck","Every window as a live thumbnail, with Places and Hot Edges."),
 ("settings","No dead toggles","Real Settings only. Multi-value fields preview first; Cancel writes nothing."),
 ("palette","Everything is a token","Colours, sizes, radii and durations in live-reloaded TOML. No restart."),
 ("lock","Your login screen","Real PAM lock: position, card or minimal, clock, wallpaper, accent."),
]
APPS = "Notes, Calendar, Reminders, Photos, Music, Player, Podcasts, Voice Notes, Contacts, Maps, Clock, Weather, Calculator, Preview, Screenshot, Fonts, Sticky Notes, Widgets and the Markhor Store"

# ---------- Home ----------
home = f"""
<section class="relative overflow-hidden">
<img src="assets/highlands.png" alt="" class="absolute inset-0 h-full w-full object-cover">
<div class="absolute inset-0 bg-gradient-to-b from-black/25 via-transparent to-mbg dark:to-dbg"></div>
<div class="m-gutter relative mx-auto m-shell pt-16 text-center sm:pt-24" style="padding-bottom:var(--section-gap)">
<img src="assets/logo/markhor-circle-white.svg" alt="Markhor logo — a leaping markhor in a circle" class="mx-auto h-28 w-28 drop-shadow-lg sm:h-36 sm:w-36">
<p class="mx-auto mt-6 w-fit rounded-full border border-white/35 bg-black/25 px-3.5 py-1 text-xs font-semibold text-white sm:text-sm">0.1.4.1 released · amd64 / arm64 / armhf / i386 · 24 December 2026</p>
<h1 class="mx-auto mt-5 max-w-3xl text-4xl font-bold leading-[1.05] tracking-tight text-white sm:text-6xl">A familiar desktop,<br>built from scratch in Rust.</h1>
<p class="mx-auto mt-5 max-w-2xl text-lg leading-relaxed text-white/85">Markhor is a macOS-inspired desktop for Linux (X11) — its own window manager, menu bar, Dock and apps, every visual value yours to change.</p>
<div class="mt-8 flex flex-wrap justify-center gap-3">
<a class="{BTN}" href="downloads.html">Download 0.1.4.1</a><a class="inline-flex items-center gap-2 rounded-full border border-white/40 bg-black/25 px-6 py-3 font-semibold text-white shadow-card transition hover:bg-black/35" href="preview.html">See it first</a></div>
<p class="mt-4 text-sm text-white/80">GPL-3.0-or-later · Debian / Ubuntu / Raspberry Pi OS .deb · X11 · a hobby project, so expect rough edges</p>
<div class="mx-auto mt-12 max-w-4xl text-left">{shot("desktop-light.png","Markhor desktop in light mode: menu bar, Markhor Highlands wallpaper, widgets, floating Dock","Markhor 0.1.4 desktop, Markhor Highlands default wallpaper, demo user Alex.")}</div>
</div></section>
<div class="m-sections">
<section>{stats(("232","metric tokens, live-reloaded"),("676","unit tests passing in 0.1.4.1"),("21","first-party GUI apps, verified"),("4","architectures: amd64 to Pi"))}</section>
<section id="video">
<h2 class="text-3xl font-bold tracking-tight">Watch the elements</h2>
<p class="mt-3 max-w-2xl leading-relaxed text-msub dark:text-dsub">85 seconds of the design system itself — tokens, the glass Dock assembling, Settings, wallpapers, apps. Animated from Markhor's real tokens, logo and icons, honestly not a live screen recording.</p>
<figure class="video-frame mx-auto overflow-hidden rounded-card border border-mborder bg-msurface shadow-window dark:border-dborder dark:bg-dsurface">
<div class="flex items-center gap-2 border-b border-mborder px-3.5 py-2.5 dark:border-dborder" aria-hidden="true"><span class="h-3 w-3 rounded-full bg-close"></span><span class="h-3 w-3 rounded-full bg-min"></span><span class="h-3 w-3 rounded-full bg-max"></span></div>
<video controls playsinline preload="none" poster="assets/markhor-elements-poster.jpg" width="1280" height="720" aria-label="Markhor Desktop — Elements: animated tour of the Markhor design system, 85 seconds, captions burned in">
<source src="assets/markhor-elements-720p.mp4" type="video/mp4">
Your browser cannot play this video. <a href="assets/markhor-elements-720p.mp4">Download markhor-elements-720p.mp4</a> (5.2 MB).
</video>
<figcaption class="shot-caption text-sm text-msub dark:text-dsub">Markhor Desktop — Elements · 1:25 · 720p · voiceover with captions burned in, so it works muted. Nothing loads or plays until you press play. <a class="underline" href="assets/markhor-elements-720p.mp4">Download the MP4</a> (5.2 MB).</figcaption>
</figure>
</section>
<section>
<h2 class="text-3xl font-bold tracking-tight">Its own names, its own code</h2>
<p class="mt-3 max-w-2xl leading-relaxed text-msub dark:text-dsub">Familiar enough for day one, honest enough to be ours. No Apple code, artwork, fonts or assets. <a class="underline" href="blog-the-names.html">Why the names?</a></p>
<div class="card-grid sm:grid-cols-2 lg:grid-cols-3">{''.join(card(*f) for f in FEATURES)}</div>
</section>
<section>
<h2 class="text-3xl font-bold tracking-tight">Look, don't read</h2>
<div class="card-grid md:grid-cols-3">
{shot("minder.png","Minder file manager","Minder — files, with Quick Peek.")}
{shot("moonlight.png","Moonlight search","Moonlight — search and arithmetic.")}
{shot("settings-appearance.png","System Settings, Appearance","Settings — real controls, live preview.")}
</div>
<a class="mt-5 inline-flex items-center gap-1 font-semibold text-maccent dark:text-daccent" href="preview.html">All screenshots {icon('chevron-right','h-4 w-4')}</a>
</section>
<section><div class="split-grid lg:grid-cols-2">
<div><h2 class="text-3xl font-bold tracking-tight">A Dock that floats over your work</h2>
{ticks("Maximised apps use the whole screen — no reserved band by default.","Magnification, drag to resize, auto-hide, Trash, Magic Lamp minimise.","Compositor-off remote sessions are first-class, not a fallback.","GUI never runs as root; privileged work goes through polkit.")}
<a class="mt-5 inline-flex items-center gap-1 font-semibold text-maccent dark:text-daccent" href="guide-customisation.html">Make it yours {icon('chevron-right','h-4 w-4')}</a></div>
{shot("dock-overlay.png","Markhor Dock floating over maximised Notes","The Dock over maximised Notes — no reserved band.")}
</div></section>
<section>
<h2 class="text-3xl font-bold tracking-tight">Is it for you yet?</h2>
<div class="card-grid md:grid-cols-2">
<div class="card"><h3>Try it now if</h3>{ticks("You run Debian or Ubuntu on X11, current session kept beside it.","You want every colour and radius in text files you control.","You enjoy reporting bugs in young software.")}</div>
<div class="card"><h3>Wait, or use a VM, if</h3>{bullets("You need Wayland — Markhor is X11 only.","You need its own greeter, Secret Service, or wallpaper Span. None exist yet.","The machine must never surprise you.")}</div>
</div>
<p class="mt-4 text-sm text-msub dark:text-dsub">The full, unsoftened list: <a class="underline" href="blog-honest-limits.html">Honest limits</a>.</p>
</section>
<section>
<h2 class="text-3xl font-bold tracking-tight">From the blog</h2>
<div class="card-grid sm:grid-cols-3">
{card("zap","Markhor 0.1.4.1 is out","Performance round and one integrated Player window.","blog-markhor-0-1-4-1.html")}
{card("palette","Everything is a token","Why there are no hard-coded values.","blog-everything-a-token.html")}
{card("zap","What a real server caught","0.1 broke on fresh install. Lessons.","blog-markhor-0-1-1.html")}
</div></section>
<section><div class="card">
<h2 class="text-2xl font-bold tracking-tight">Read this before you install</h2>
<p class="card-lead max-w-3xl text-msub dark:text-dsub">A <strong class="text-mtext dark:text-dtext">hobby project</strong>, built with <strong class="text-mtext dark:text-dtext">AI-assisted coding, human-directed by Mehtab (NXTSDEV)</strong>. Errors are expected. No warranty, no liability. Keep your previous session, back up first.</p>
<div class="mt-6 flex flex-wrap gap-3"><a class="{BTN}" href="guide-install.html">Install guide</a><a class="{BTN2}" href="faq.html">Honest FAQ</a></div>
</div></section></div>"""
page("index.html","Markhor desktop","Markhor 0.1.4.1 — a macOS-inspired desktop environment for Linux (X11), written in Rust. Free software, GPL-3.0-or-later, by NXTSDEV.",home)


# ---------- Preview ----------
GALLERY = [
 ("The desktop",[
  ("desktop-light.png","Markhor desktop, light mode","Desktop, light."),
  ("desktop-dark-comp-off.png","Markhor desktop, dark, compositor off","Desktop, dark, compositor off."),
  ("dock-overlay.png","Dock floating over a maximised window","Dock over a maximised app."),
  ("start-menu.png","The Markhor menu open","The Markhor menu."),
  ("widgets.png","Desktop widgets","Widgets."),
  ("mission-deck.png","Mission Deck window overview","Mission Deck — windows across Spaces 1–4.")]),
 ("Finding things",[
  ("minder.png","Minder file manager","Minder — files."),
  ("moonlight.png","Moonlight search","Moonlight — search."),
  ("markpad.png","Markpad app grid","Markpad — app grid."),
  ("control-hub.png","Control Hub","Control Hub — honest status tiles."),
  ("notice-center.png","Notice Center","Notice Center — cards sized by their text.")]),
 ("Apps",[
  ("notes-app.png","Notes app","Notes."),
  ("calendar-app.png","Calendar app","Calendar."),
  ("weather-app.png","Weather app","Weather — real spacing in the stat cards."),
  ("calculator.png","Calculator app","Calculator."),
  ("store-app.png","Markhor Store","Markhor Store — apt, never root GUI.")]),
 ("Settings and themes",[
  ("settings-appearance.png","Settings, Appearance","Settings — Appearance."),
  ("settings-moonlight.png","Settings, Moonlight","Settings — Moonlight."),
  ("theme-editor.png","Theme Editor","Theme Editor — tokens, live."),
  ("about-light.png","Settings About page, light","About, light."),
  ("about-dark.png","Settings About page, dark","About, dark.")]),
 ("Motion — 0.1.4",[
  ("settings-motion-014.png","Settings Motion and Animation sliders, 0.1.4","Motion &amp; Animation — speed, intensity, frame rate, per-surface durations (0.1.4)."),
  ("dock-magnified-014.png","Dock magnification compositor-on, 0.1.4","Dock magnification, compositor-on, no black halo (0.1.4).")]),
 ("Wallpapers and widgets",[
  ("wallpaper-gallery.png","Wallpaper settings showing Markhor Highlands, Fill Screen","Wallpaper settings — Highlands, the new default."),
  ("settings-widgets.png","Settings Desktop Widgets switches","Desktop Widgets — master and per-card switches."),
  ("desktop-new-wallpaper.png","Desktop with the Markhor Highlands default wallpaper, widgets off","Markhor Highlands, the new default, widgets off.")]),
 ("Login",[
  ("lock-minimal.png","Minimal lock screen, light, demo user Alex","Minimal, light. Demo user Alex."),
  ("lock-left-minimal.png","Left Minimal lock screen, demo user Alex","Left Minimal — one left edge."),
  ("lock-dark.png","Minimal lock screen, dark, compositor off","Minimal, dark, compositor off."),
  ("login-settings.png","Login Screen settings with live preview","Login Screen settings, live preview.")]),
]
page("preview.html","Preview","Real scripted proof screenshots of Markhor — desktop, Minder, Moonlight, apps, Settings, Dock and lock screen, light and dark.",
 f'<div class="m-page">{h1("Preview","Scripted proof screenshots of the real session, not mock-ups — re-captured 18 December 2026 from the 0.1.4 session (Highlands default, demo user Alex); the desktop is unchanged in 0.1.4.1 apart from Player and performance. Click any image for full size.")}'
 + chips("Real session","Demo user Alex","Compositor-off included","Screenshots: Markhor 0.1.4","Download: 0.1.4.1")
 + "".join(f'<h2 class="block-top text-2xl font-bold tracking-tight">{g}</h2><div class="card-grid md:grid-cols-2">'
           + "".join(shot(*s) for s in shots) + "</div>" for g,shots in GALLERY)
 + '<div class="card block-top"><h3>What a screenshot cannot prove</h3>'
 '<p class="card-lead text-sm leading-relaxed text-msub dark:text-dsub">Your hardware. Brightness, Bluetooth, printers and battery are probe- or fixture-proved on many setups, not proved on a wide range of machines. Every screenshot on this site was re-captured on 18 December 2026 from the 0.1.4 session (Markhor Highlands default wallpaper, demo user Alex) — the same desktop the 0.1.4.1 download installs, apart from the Player integrated window and the performance round. See <a class="underline" href="blog-honest-limits.html">Honest limits</a>.</p></div></div>')

# ---------- Downloads ----------
arch_rows = "".join(
 f'<div><dt class="font-semibold"><a class="underline" href="{DL0141}/markhor_0.1.4.1_{a}.deb"><code>markhor_0.1.4.1_{a}.deb</code></a></dt>'
 f'<dd class="text-msub dark:text-dsub">{m} — {z}<br><span class="break-all font-mono text-xs">SHA-256 {h}</span></dd></div>'
 for a,m,z,h in ARCHES)
page("downloads.html","Downloads","Download Markhor 0.1.4.1 for Debian, Ubuntu and Raspberry Pi OS (.deb for amd64, arm64, armhf and i386), verify the SHA-256, and read the honest requirements.",
 wrap(h1("Downloads","0.1.4.1, 24 December 2026. Four architectures — use this version, not 0.1, 0.1.1 or 0.1.4.")+f"""
<div class="card block-top">
<div class="flex flex-wrap items-center gap-4"><img src="assets/logo/markhor-circle.svg" alt="" class="h-14 w-14 dark:hidden"><img src="assets/logo/markhor-circle-white.svg" alt="" class="hidden h-14 w-14 dark:block">
<div class="min-w-0"><p class="text-xl font-bold">Markhor 0.1.4.1</p><p class="text-sm text-msub dark:text-dsub">Debian bookworm+ / Ubuntu 24.04+ / Raspberry Pi OS · X11 session</p></div>
<a class="{BTN} w-full justify-center sm:ml-auto sm:w-auto" href="{DEB_URL}">Download amd64 .deb</a></div>
<p class="card-note text-sm text-msub dark:text-dsub">Not sure which package? Run <code>dpkg --print-architecture</code> and download the one that ends in that name.</p>
<dl class="mt-6 space-y-3 text-sm">{arch_rows}</dl>
<p class="card-note text-sm text-msub dark:text-dsub"><a class="underline" href="{REL0141}">v0.1.4.1 GitHub Release</a> · <a class="underline" href="{SUMS_URL}"><code>SHA256SUMS-0.1.4.1</code></a> (all four packages + manual) · <a class="underline" href="{MANUAL_URL}">manual PDF</a> (47 pages, 0.1.4.1). Checksum differs? Do not install.</p></div>
{chips("Four architectures","One extra session","Current desktop untouched","GUI never root")}
<h2>Install</h2>
<pre><code>sha256sum -c SHA256SUMS-0.1.4.1   # your package must say OK
sudo apt install ./markhor_0.1.4.1_amd64.deb   # or _arm64 / _armhf / _i386</code></pre>
<p>Log out, pick <strong>Markhor</strong> in the session menu. <code>apt</code> pulls dependencies; plain <code>dpkg -i</code> does not. Remove: <code>sudo apt remove markhor</code> — <code>~/.config/markhor</code> stays. Full walk-through, including Raspberry Pi: <a href="guide-install.html">install guide</a>.</p>
<div class="card-grid md:grid-cols-2">
<div class="card"><h3>Requirements, honestly</h3>{bullets("<strong>X11 only.</strong> No Wayland session.","Debian <strong>bookworm</strong> (12) or newer, Raspberry Pi OS bookworm/trixie, or Ubuntu 24.04+.","A display manager — no Markhor greeter yet.","Patience. Keep your previous session installed.")}</div>
<div class="card"><h3>Good to know</h3>{bullets("<strong>Not 0.1:</strong> its dependency bug blocked Ubuntu. <strong>0.1.1 and 0.1.4 are superseded</strong> by 0.1.4.1.","<strong>ARM/i386 are qemu-smoke-tested, not yet run on real Pi/32-bit hardware.</strong> GPU, performance and thermals on a Pi are unproven — reports welcome.","Pi 1 / Zero / Zero W (ARMv6) cannot run Markhor. Pi 4/5: 64-bit OS + <code>arm64</code>.","Pre-rename config is <strong>copied</strong> across automatically; old directories untouched.")}</div>
</div>
<h2>Before you install: no warranty, no liability</h2>
{LEGAL}"""))

# ---------- Releases / Archives ----------
page("releases.html","Releases","Markhor releases: 0.1.4.1 (performance round, Player integrated window), 0.1.4, 0.1.1, 0.1. Versioning goes slowly: 0.1, 0.1.1, 0.1.4, 0.1.4.1, then 0.1.4.2-style steps.",
 wrap(h1("Releases","Upward from 0.1, slowly. No promised dates — a date invented for a web page helps nobody.")+f"""
{chips("0.1.4.1 — download","0.1.4 — superseded","0.1.1 — superseded","0.1 — superseded")}
<h2>Markhor 0.1.4.1 — 24 December 2026</h2>
<p>A small step after 0.1.4: the two rounds the owner asked for after testing 0.1.4 on a 2-core/956 MB compositor-off remote session. <strong>Use 0.1.4.1.</strong> <a href="blog-markhor-0-1-4-1.html">Release post</a> · <a href="{GH}/blob/dev/docs/RELEASE-0.1.4.1.md">full release notes</a>.</p>
<div class="card"><h3>676/676 tests · daily-driver gate green · Player proof green</h3>{ticks(
"<strong>Performance round:</strong> SVG glyphs and icons rasterised in-process via librsvg instead of forking <code>rsvg-convert</code> before first paint (Settings execve at start 129 → 1, Files 97 → 1, panel 61 → 1), no <code>which</code> forks, stripped opt-level-3 binaries about 21–29% smaller, session token applies off the startup path, remote-motion scale 0.65 so remote animation takes a third fewer frames.",
"<strong>Player: one integrated window.</strong> The video stage is embedded in the Player window with play/pause, seek bar and clock, volume/mute, fullscreen, open file/URL, playlist, recents, chapters, subtitles and speed all in-window. Stage click pauses, double-click is fullscreen.",
"<strong>Same four architectures</strong> — amd64, arm64 and armhf (Raspberry Pi), i386 — all linked against Debian bookworm. ARM/i386 are qemu-smoke-tested, <strong>not yet run on real Pi/32-bit hardware</strong>.",
"<strong>Audit state carried:</strong> 569 PASS + 196 PASS-retested, 18 partial, 96 hardware rows untestable here, with the Player integrated-window row retested.")}</div>
<p><code>markhor_0.1.4.1_amd64.deb</code> · {SIZE}<br>SHA-256 <code>{SHA}</code><br>arm64, armhf and i386 sizes and checksums are on the <a href="downloads.html">downloads page</a>.</p>
<p><a href="downloads.html">Download</a> · <a href="{REL0141}">GitHub Release v0.1.4.1</a> · <a href="{SUMS_URL}">SHA256SUMS-0.1.4.1</a> · <a href="{MANUAL_URL}">Manual PDF</a> (47 pages)</p>
<h2>Markhor 0.1.4 — 23 December 2026 (superseded)</h2>
<p>Everything since 0.1.1 in one batch, and the first release to go through the full one-by-one audit gate before publishing. Superseded by 0.1.4.1 above. <a href="blog-markhor-0-1-4.html">Release post</a> · <a href="{GH}/blob/dev/docs/RELEASE-0.1.4.md">full release notes</a>.</p>
<div class="card"><h3>671/671 tests · daily-driver gate green · 21/21 apps verified</h3>{ticks(
"<strong>Four architectures:</strong> amd64, arm64 and armhf (Raspberry Pi), i386 — same code, all linked against Debian bookworm. ARM/i386 are qemu-smoke-tested, <strong>not yet run on real Pi/32-bit hardware</strong>.",
"<strong>Dock at a measured 60 fps, animations everywhere again</strong>, including compositor-off and remote sessions, with real motion/opacity options in Settings. <a class='underline' href='blog-motion-0-1-4.html'>The story, with numbers</a>.",
"<strong>Minimal login redesign</strong> (card / one-column / no box, live preview), desktop-widget switches, and <strong>Markhor Highlands</strong> as the fresh-profile default wallpaper.",
"<strong>Full 885-row audit, then fixes:</strong> 569 PASS + 196 PASS-retested, 18 partial, 96 hardware rows untestable here — stated, not hidden.",
"<strong>Performance round:</strong> no more <code>date</code> forks 33x/second, no backend-probe executions before first paint, event loops that block instead of sleep-polling. Idle shell ~100 ms CPU and ~114 MB per 10 s on 2 cores, compositor off.")}</div>
<p><code>markhor_0.1.4_amd64.deb</code> · {SIZE014}<br>SHA-256 <code>{SHA014}</code></p>
<p><a href="{REL014}">GitHub Release v0.1.4</a> · <a href="{SUMS014}">SHA256SUMS-0.1.4</a></p>
<h3>Known issues — still true in 0.1.4.1</h3>
<div class="card"><h3>Unsoftened</h3>{bullets("ARM/i386 not hardware-tested yet (qemu-user smoke only); Pi GPU/performance/thermals unproven.","96 of 885 audit rows are hardware paths untestable in the build environment; 18 partial.","No system tray, no own Secret Service, no ScreenCast portal, no full CJK IME.","No own greeter. Opt-in styling in <code>/usr/share/markhor/greeter</code>, never auto-applied.","X11 only. No Wayland session.","Wallpaper Span and per-display wallpapers deferred.","Tested mainly on Debian/Ubuntu, including compositor-off remote sessions.")}</div>
<h2>Markhor 0.1.1 — 17 December 2026 (superseded)</h2>
<p>Same-day fixes for what a fresh install exposed. Superseded by 0.1.4 and then 0.1.4.1 above; kept here as history.</p>
<div class="card"><h3>Fixed</h3>{ticks("<strong>Packaging:</strong> 0.1 named <code>libgobject-2.0-0</code>, which Ubuntu does not ship — not installable there.","<strong>Black Dock corners</strong> compositor-off, on older Xorg and remote sessions.","<strong>Hidden desktop widgets</strong> and a wrapping About chip.")}</div>
<p><code>markhor_0.1.1_amd64.deb</code> · {SIZE011}<br>SHA-256 <code>{SHA011}</code></p>
<p><a href="{REL011}">GitHub Release v0.1.1</a> · <a href="{SUMS011}">SHA256SUMS-0.1.1</a> · <a href="blog-markhor-0-1-1.html">What a real server caught</a></p>
<h2>Markhor 0.1 — 17 December 2026 (superseded)</h2>
<p>First tagged release, first under the Markhor name: window manager and compositor, menu bar, Dock, Minder, Moonlight, Markpad, Mission Deck, Control Hub, Notice Center, Settings, PAM lock screen, Store, first-party apps. <a href="blog-markhor-0-1.html">Release post</a>.</p>
<p>Every version's record, known limits included, is in <a href="{GH}/blob/dev/STATUS.md">STATUS.md</a>. Next: small 0.1.4.2-style steps, fixes from real use first.</p>"""))

page("archives.html","Archives","Superseded Markhor releases (0.1.4, 0.1.1, 0.1) and the 0.0.x development history — recorded version by version, known limits included.",
 wrap(h1("Archives","Superseded releases and the long 0.0.x series. History, not a download shelf — the download is 0.1.4.1.")+f"""
{stats(("0.0.249","last development version"),("Dec 2026","the whole story so far"),("0","fake download links"),("3","superseded releases"))}
<h2>Superseded: 0.1.4</h2>
<p>23 December 2026, replaced by <a href="downloads.html">0.1.4.1</a> on 24 December after the owner tested it on a small remote session and asked for a performance round and an integrated Player window. Real links, for the record: <a href="{REL014}">GitHub Release v0.1.4</a> · <a href="{DEB014}"><code>markhor_0.1.4_amd64.deb</code></a> ({SIZE014}, SHA-256 <code>{SHA014}</code>) · <a href="{SUMS014}">SHA256SUMS-0.1.4</a>. Install 0.1.4.1 instead.</p>
<h2>Superseded: 0.1.1</h2>
<p>17 December 2026, replaced by 0.1.4 on 23 December and then <a href="downloads.html">0.1.4.1</a>. It fixed 0.1's fresh-install bugs and was the download for six days; 0.1.4 includes all of it plus the login redesign, Highlands, motion, audit fixes, performance work and four architectures. Real links, for the record: <a href="{REL011}">GitHub Release v0.1.1</a> · <a href="{DEB011}"><code>markhor_0.1.1_amd64.deb</code></a> ({SIZE011}, SHA-256 <code>{SHA011}</code>) · <a href="{SUMS011}">SHA256SUMS-0.1.1</a>. Install 0.1.4.1 instead.</p>
<h2>Superseded: 0.1</h2>
<p>17 December 2026, replaced the same day by 0.1.1. Not installable on Ubuntu (dependency bug); fresh installs could show black Dock corners and hidden widgets. Never a GitHub Release download, so no package or checksum to link honestly; source tag <a href="{GH}/tree/v0.1">v0.1</a>. Do not install a 0.1 package.</p>
<div class="card-grid md:grid-cols-2">
<div class="card"><h3>What the record contains</h3>{bullets("Well over two hundred numbered versions, each with changes, proofs and known limits.","An earlier working name; config from those builds copies across automatically.","Proofs in <code>scripts/</code>, screenshots in <code>docs/screenshots</code> — runnable yourself.")}</div>
<div class="card"><h3>Why no 0.0.x downloads</h3>{bullets("0.0.x packages were local test builds, never releases.","Several contain bugs later versions fix.","This page will not fake links for builds never released.")}</div>
</div>
<h2>Read it</h2>
<ul><li><a href="{GH}/blob/dev/STATUS.md">STATUS.md</a> — version by version</li>
<li><a href="{GH}/tree/dev/docs/screenshots">docs/screenshots</a> — watch it change</li>
<li><a href="{GH}/tree/dev/scripts">scripts/</a> — the gates each version passed</li></ul>"""))


# ---------- Blog ----------
# All posts are honestly dated 17 December 2026: the project is a December
# 2026 project, 0.1/0.1.1/0.1.2 all land that day, and the retrospective
# posts say they are retrospectives. No invented history, users or dates.
POSTS = []
def post(slug, cat, title, summary, img, alt, body, date="2026-12-17", datelabel="17 December 2026"):
    POSTS.append(dict(slug=slug, cat=cat, title=title, summary=summary, img=img, alt=alt, body=body, date=date, datelabel=datelabel))

post("blog-markhor-0-1-4-1.html","Release","Markhor 0.1.4.1: faster starts, one Player window",
 "A small step after 0.1.4: no more rsvg-convert fork storm before first paint, stripped binaries, calmer remote motion, and Player with the video stage inside its own window.",
 "desktop-light.png","Markhor desktop, Highlands wallpaper, demo user Alex", f"""
<p>Markhor 0.1.4.1 is out today, 24 December 2026, one day after 0.1.4. That is not a new feature batch — it is the two rounds the owner asked for after testing 0.1.4 on a 2-core, 956 MB compositor-off remote session and reporting, plainly, that the desktop still felt slow, apps took too long to open, and Player was two windows where it should be one. <a href="downloads.html">Download it</a> — same four packages: amd64, arm64, armhf (Raspberry Pi) and i386.</p>
<h2>The fork storm before first paint</h2>
<p>Every glyph and SVG icon used to fork <code>rsvg-convert</code> before an app could paint — Settings about eight spawns, the panel about four, Markpad dozens — each paying process start, library initialisation and a full PATH search, sequentially. Worse, where <code>rsvg-convert</code> was missing, the raster cache never filled and the failed-fork storm repeated on every launch forever. Glyphs and icons are now rasterised in-process via librsvg, with the subprocess kept only as a fallback. Measured the load-insensitive way, by counting execve at start: Settings 129 → 1, Files 97 → 1, panel 61 → 1, launcher 17 → 1. The panel also forked <code>which</code> ten times at startup; there are no <code>which</code> forks anywhere now. Shipped binaries are stripped opt-level-3 builds, about 21–29% smaller, so a cold app start on a swap-pressured box pages in less dead symbol weight. Session token applies and the hardware probe moved off the startup path, so the desktop appears before they finish. And remote motion defaults to a 0.65 scale — still a Settings token — so a 240 ms window-open is 156 ms in a remote session: a third fewer frames for the RDP pipe to re-encode, motion still visible. Wall-clock launch times were not re-measured on a quiet box, and this post will not pretend otherwise; the counts and sizes above are the evidence, and real use is the gate.</p>
{shot("desktop-light.png","Markhor desktop, light, Highlands","0.1.4 session, light, Markhor Highlands default. Demo user Alex. The desktop is unchanged in 0.1.4.1 apart from Player and performance.")}
<h2>Player: one window</h2>
<p>The video stage is now embedded in the Player window, with every control in-window: play/pause, seek bar and clock, volume and mute, fullscreen with the control bar retained, open file or URL, playlist, recents, chapters, subtitles and speed. Clicking the stage pauses, double-clicking is fullscreen, the wheel changes volume, and Space/K, arrow keys and J/L, M, F, Esc and N/P all work. mpv embeds directly; ffplay's window is adopted into the stage, and may be visible separately for a fraction of a second before adoption. Embedded subtitle selection still needs the recommended mpv; an external .srt sidecar works without it.</p>
<h2>Verified, and still true</h2>
<p>Before release: 676 unit tests, the daily-driver gate end to end, the Player integrated-window proof in a real compositor-off session, the amd64 package installed into a fresh Debian bookworm tree with its dependency closure resolved from bookworm, and the ARM/i386 packages smoke-tested under qemu-user. The audit state carries from 0.1.4: 569 pass, 196 pass after retest, 18 partial, 96 hardware rows untestable here, with the Player row retested. Still true: no Wayland session, no own greeter, no system tray, no own Secret Service, no ScreenCast portal, and the ARM packages are not yet run on a real Pi. It is a hobby project, AI-assisted and human-directed, provided as-is with no warranty and no liability. Keep your previous session, back up first, verify the checksum — <code>SHA256SUMS-0.1.4.1</code> covers all four packages and the manual — and tell us what breaks.</p>
<p><a href="downloads.html">Downloads</a> · <a href="{REL0141}">GitHub Release v0.1.4.1</a> · <a href="releases.html">Release notes</a></p>
""", date="2026-12-24", datelabel="24 December 2026")

post("blog-markhor-0-1-4.html","Release","Markhor 0.1.4: four architectures, Highlands, and the audit",
 "0.1.4 batches six days of work: Raspberry Pi and 32-bit packages, a 60 fps Dock, the Minimal login, an 885-row audit and a performance round. With the limits stated plainly.",
 "desktop-light.png","Markhor 0.1.4 desktop, Highlands wallpaper, demo user Alex", f"""
<p>Markhor 0.1.4 is out today, 23 December 2026, six days after 0.1.1. It is one batch, versioned once, the way the project now works: everything since 0.1.1, tested together, released together. <a href="downloads.html">Download it</a> — there are four packages this time.</p>
<h2>Raspberry Pi and 32-bit, honestly labelled</h2>
<p>0.1.4 ships <code>amd64</code>, <code>arm64</code> (Pi 3/4/5/Zero 2 W, 64-bit OS), <code>armhf</code> (Pi 2/3/4/5, 32-bit OS) and <code>i386</code> packages, all the same code, all linked against Debian bookworm so the floor is bookworm / Raspberry Pi OS bookworm / Ubuntu 24.04+ everywhere. Pi 1 and Zero (ARMv6) cannot run it. The honest part: the ARM and i386 packages are cross-built and smoke-tested under qemu-user emulation — <strong>not yet run on a real Pi</strong>. GPU behaviour, performance and thermals there are unproven until someone tries it, keeps their old session, and reports back. That report is the most useful thing a Pi owner can send this project.</p>
{shot("desktop-light.png","Markhor 0.1.4 desktop, light, Highlands","0.1.4, light, Markhor Highlands default. Demo user Alex.")}
<h2>What else is in the batch</h2>
<p>The Dock runs at a measured 60 fps and animations are everywhere again, including compositor-off remote sessions, with real speed, intensity and opacity options. The login screen was redesigned — Minimal is now one column with no box — and <strong>Markhor Highlands</strong> is the fresh-profile default wallpaper. Desktop widgets got real switches. Then the unglamorous part: a full one-by-one audit, 885 rows covering every app, Settings page, shortcut and shell surface, followed by fix rounds for the 215 failures it found. Final state: 569 pass, 196 pass after retest, 18 partial, 96 hardware rows that could not be tested in this environment at all. A profile-first performance round removed a <code>date</code> fork 33 times a second and backend probes that cost ~300 ms before first paint; idle, the whole shell uses about 100 ms of CPU and 114 MB per 10 seconds on two cores, compositor off.</p>
<p>Before release: 671 unit tests, the daily-driver gate end to end, all 21 GUI apps launched and interacted with, and a clean install in a fresh Debian bookworm system. The manual is updated too — 47 pages, multi-arch and Pi install included.</p>
<h2>Still true</h2>
<p>No Wayland session, no own greeter, no system tray, no own Secret Service, no ScreenCast portal. Hardware paths are still proved on fewer real machines than they should be. It is a hobby project, AI-assisted and human-directed, provided as-is with no warranty and no liability. Keep your previous session, back up first, verify the checksum — <code>SHA256SUMS-0.1.4</code> covers all four packages and the manual — and tell us what breaks.</p>
<p><a href="downloads.html">Downloads</a> · <a href="{REL014}">GitHub Release v0.1.4</a> · <a href="releases.html">Release notes</a></p>
""", date="2026-12-23", datelabel="23 December 2026")

post("blog-motion-0-1-4.html","Performance","0.1.4: the Dock was really stuttering, and the camera lied too",
 "In-app frame timing separated a real 0.9-second pointer lag from a 24 fps capture artefact. Then the Dock went to 60 fps and animations came back everywhere.",
 "settings-motion-014.png","Settings Motion and Animation, 0.1.4", f"""
<p>The report was plain: the Dock is slow and stuttering, there are no transparency or animation options, and animations should be everything again. Before fixing anything, 0.1.4 (released 23 December 2026) measured the Dock from inside the app, with an evenly paced 120 Hz pointer sweep and a log of every frame it presented.</p>
<p>The product was guilty first. One event per full-housekeeping loop pass, no motion coalescing, a 25 ms idle sleep, a shape-change Expose storm where every burst repainted the whole bar (41–45 MB/s), the window moving and resizing per frame, and instant integer magnification with no interpolation. In a debug compositor-off build the pointer lag grew to a median 666 ms, max 902 ms, with 64 backlog draws after the pointer stopped. Release hid the lag on a fast CPU but still left 26 ms frame gaps. The earlier proof clip, captured at 24 fps and sped up under load, then made a real defect look worse — a 24 fps recording of a roughly 60 fps interface manufactures steppy motion on its own. Both things were true, and only in-app timing could say how much of each.</p>
{shot("dock-magnified-014.png","Dock magnification compositor-on, 0.1.4","Dock magnification, compositor-on. The card re-centres inside a fixed window; only the Shape follows it.")}
<h2>The fix, in the same units</h2>
<p>Drained and coalesced events, housekeeping at most every 40 ms, region damage instead of full presents, a fixed-size Dock window, float icon sizes easing to their targets, frame-rate pacing and pre-scaled icons. Same harness afterwards: 59.7–60.2 fps in every profile, median frame interval 16.6–16.7 ms, pointer lag around zero, about a quarter of the bytes. On the weak test server itself — 956 MB, compositor-off, the release package — nine seconds of sweeps ran at 56.8 motion fps with a 16.68 ms median interval. What XRDP encoding does on top of that is still for a real remote playtest to judge; this page will not claim it.</p>
<h2>Animations everything again</h2>
<p>They had quietly disappeared where it mattered most. The reduced profile — compositor-off and remote sessions — cut every duration to 45%, so a 120 ms menu became 54 ms, one or two frames; Markpad, Mission Deck and the minimise effect were instant; and every compositor-off popover was instant opaque. Full durations are back, with frame fps as the cost control, and compositor-off popovers slide their shaped window. New motion covers window open and maximise for all apps, Places, Notice Center in and out, banners, Moonlight results, Settings pages and switch knobs, the lock screen entrance, shake and unlock, widgets, Dock tooltips and auto-hide, and a wallpaper crossfade compositor-on. Frame counts, speed, intensity, off and Reduce Motion are asserted from animation logs, not from a capture's opinion.</p>
{shot("settings-motion-014.png","Settings Motion and Animation sliders","Motion &amp; Animation: speed, intensity, frame rate and per-surface durations. Dock opacity, magnification and bounce live in Desktop &amp; Dock.")}
<h2>Options, and the honest edges</h2>
<p>Settings gains real sliders: animation speed (the old label had the duration multiplier backwards), intensity, Dock opacity — true alpha compositor-on, an honest blend toward the wallpaper average compositor-off, never a wallpaper slice — magnification amount, launch bounce and per-surface durations. A black Dock slab found along the way turned out to be a stale compositor decision left in the same X server giving the Dock a window with no alpha; the session now clears it before spawning anything.</p>
<p>Still true: window close is instant, because X11 destroy is destroy; most overlay exits are instant except Notice Center and unlock; in-app sheets and scrolling are instant; compositor-off popovers cap around 30 fps while the Dock paces at the frame-rate token. The proof clip for this round is 60 fps, 1280×720, compositor-off, no speedup, consecutive frames inspected — because smoothness should never again be judged from a camera that steps.</p>
<p>0.1.4 shipped on 23 December 2026 with 671 tests and the daily-driver gate green: <a href="downloads.html">download it</a>.</p>
""")

post("blog-login-redesign.html","Design","The 0.1.2 login redesign: deleting the box",
 "Minimal had a box, a stranded clock and two thirds of a dead screen. 0.1.2 replaces all three with one column.",
 "lock-minimal.png","Minimal lock screen, demo user Alex", f"""
<p>The verdict on the old Minimal login screen was short: it sucked, fix it. Looking at the proof screenshots, it was hard to argue. Left Minimal was a heavy dark slab with a hard outline, a clock centred over it but wider than the slab, and contents centred inside a left-hand box — so nothing on screen shared an edge with anything else. A tiny accent logo floated nearby, unrelated. Two thirds of the screen were dead. Minimal proper was worse in a different way: a flat dark gradient, a huge clock stranded at the top, a near-black avatar disc, a one-pixel underline field that nearly vanished, and an empty bottom half. There was a further embarrassment: no true Minimal screenshot had ever been captured by the proofs, so the preset had shipped effectively unseen.</p>
<p>0.1.2 was the redesign; it shipped as part of <a href="downloads.html">0.1.4</a> on 23 December 2026.</p>
{shot("lock-minimal.png","Minimal lock screen, light, demo user Alex","Minimal, light. No box — one column over a soft scrim. Demo user Alex.")}
<h2>One column, no box</h2>
<p>The central decision was subtraction. Both presets are now one intentional column sitting on your own blurred wallpaper, dimmed slightly, with no box at all. What replaces the box is a soft scrim that follows the composition: a page gradient behind a left or right column, a vignette behind a centred one. The old box-opacity setting was not deleted or left dead — it now sets the scrim strength, which is the same job described honestly.</p>
<p>The clock travels with the column instead of being pinned to the top of the screen. That sounds like a small thing and it is the whole design. A login screen is read top to bottom — date, time, who, password — so those elements should be one stack with measured gaps, not furniture scattered across a wallpaper. At 1280×720 the measured rhythm is a 32-pixel step from clock to column, 22 to the avatar, 26 to the field, and a 252×38 password field. Numbers like that are in the proof output, not eyeballed afterwards.</p>
<p>Details followed the same logic. The avatar is smoked glass with a hairline rather than a black disc. The name is your human display name, from GECOS, falling back to a raised username. The password field is frosted glass with one thin accent hairline — visible, calm, and obviously the thing you type into. Power buttons became faint glass. The logo became a quiet mark rather than a small bright badge asking for attention at the exact moment you want to type a password and leave.</p>
<h2>Left Minimal is editorial</h2>
{shot("lock-left-minimal.png","Left Minimal lock screen, demo user Alex","Left Minimal: date, clock, picture, name, field and mark share one left edge.")}
<p>Left Minimal got the stricter treatment. Date, clock, picture, name, field, logo and chips all share one left edge, at a real page margin: 98 pixels at 1280 wide, 120 at 1920, 49 at 640. The proof measures the ink, not just the layout boxes — content at 98, clock ink at 104, name ink at 99, logo at 98 — because aligned boxes with unaligned glyphs still look wrong. Invisible boxes carry no padding, either. Padding belongs to a visible card; keeping it on an invisible one was part of why the old version drifted.</p>
<h2>New settings, none of them dead</h2>
<p>A redesign that only changes presets would break Markhor's own rules, so the new pieces are real settings in Settings, Login Screen, with live preview: column alignment (centred or left), the frosted-glass field, and the quiet mark. The underline field style is now one full hairline instead of a centred segment. Presets still keep your greeting, picture, wallpaper and accent when you switch.</p>
{shot("login-settings.png","Login Screen settings with live preview","Settings, Login Screen — the preview is the real lock layout.")}
<p>Capturing the new screenshots immediately caught a real bug, which is the argument for capturing them. Clicking a login preset dirtied only the clicked Settings strip, so the preview and the rows below kept showing the old preset. Login actions now repaint the page, and the proof asserts the preview actually changed — a difference of over a hundred thousand pixels in the test run, rather than a green exit code and a hope.</p>
<h2>The demo-identity gate</h2>
<p>0.1.2 also fixes a privacy mistake in how proof screenshots were made. Proof scripts had hard-set a real username, so real identity could end up in public images. Proofs now force a demo identity — Alex, on a machine called markhor-demo — typed-password captures stay in temporary directories and are never published, and an audit script fails any non-demo user or real-identity fixture. Every screenshot on this site showing a person shows Alex, who does not exist.</p>
{shot("lock-dark.png","Minimal lock screen, dark, compositor off","Minimal, dark, compositor off — remote sessions get the same design.")}
<h2>Where it stands</h2>
<p>588 of 588 unit tests pass, the audits are green, and the proof drives true preset clicks for all four presets plus the real lock in light, dark, compositor-off, and narrow at large text. What it is not: a published release, or a greeter. This is Markhor's PAM lock screen. The screen before you log in still belongs to your display manager, and wallpaper slideshow and entrance animations remain deferred, stated rather than faked. The owner's playtest is still the acceptance gate.</p>""")

post("blog-markhor-0-1-1.html","Release","What a real server caught: 0.1.1",
 "Hundreds of tests passed. A fresh install on a machine that was not the build machine found three bugs in an afternoon.",
 "desktop-dark-comp-off.png","Markhor dark, compositor off", f"""
<p>0.1 went out on 17 December 2026, and then it was installed on a real Ubuntu server — which is where the bugs were. Hundreds of unit tests and scripted screenshot gates had passed. A fresh install, with fresh configuration, on a machine that was not the build machine found three defects in an afternoon. This post is the unflattering version, because the flattering version would teach nobody anything.</p>
<h2>Bug one: the package did not install</h2>
<p>The .deb named <code>libgobject-2.0-0</code> in its dependencies. Ubuntu does not ship a package under that name: on 22.04 the library belongs to <code>libglib2.0-0</code>, and on 24.04 to the t64-renamed package. So the first tagged release of a Debian-and-Ubuntu desktop was not installable on Ubuntu at all. Local proofs never caught it because they ran binaries, not a clean package installation on a second distribution. The fix is an alternatives chain in <code>Depends</code> covering all three names — one line, once you know. Knowing required a real machine.</p>
<h2>Bug two: black Dock corners</h2>
{shot("dock-overlay.png","Dock floating over maximised Notes","The Dock over a maximised app, corners clean.")}
<p>With the compositor off, the Dock showed black corners. This one was interesting, because the client code was correct. A minimal probe on the failing host proved that Ubuntu 22.04's Xorg 21.1.4 paints a depth-32 window's rectangle black outside its bounding shape whatever the client does — correct shape rectangles, GC clipping, direct PutImage, no backing store, no background: all black. The identical depth-24 window clips correctly. Newer Xorg clips ARGB windows properly, which is exactly why it looked perfect locally.</p>
<p>The fix is structural rather than a Dock patch. Compositor-off surfaces are now created depth-24 centrally, presents clip to the recorded shape, shaped windows drop backing store and background, and the Dock shapes itself before its first map. Compositor-on keeps ARGB. Remote sessions are a first-class path in Markhor, and this was a reminder that first-class means testing on the old Xorg people actually have, not only the new one on the build box.</p>
<h2>Bug three: invisible widgets</h2>
<p>Desktop widgets stayed hidden compositor-off. They were stacked below everything with no sibling, which put them under the full-screen desktop window. With the compositor on that window is transparent, so the widgets showed through and the proofs were happy. With it off, the desktop window paints the wallpaper — over the widgets. They now stack just above the desktop window. A wrapping chip on the Settings About page was fixed in the same round: CPU model strings are shortened of their noise, and About values wrap with the row growing instead of ellipsising.</p>
{shot("widgets.png","Desktop widgets","Widgets, above the wallpaper where they belong.")}
<h2>What changed in the process</h2>
<p>The lesson is now a gate, not a memory. A standing proof starts from a completely fresh home directory, uses the release package's binaries, lets the compositor decide for itself, and asserts pixels: Dock corners are wallpaper, widgets are light where they should be light, the Dock is depth 24. Seeded configuration is banned from that proof, because seeded configuration is what hid all three bugs. Every release also gets a fresh-install dependency check on Debian and Ubuntu, an install on the test server, and a checklist that updates the website, README, manual and release notes together — a release with an unchecked box is not done.</p>
{shot("about-dark.png","Settings About, dark","About, after the wrapping-chip fix.")}
<h2>0.1.1 was the download (now superseded)</h2>
<p><a href="{REL011}">Markhor 0.1.1</a> was the published release: <a href="{DEB011}"><code>markhor_0.1.1_amd64.deb</code></a> ({SIZE011}), <a href="{SUMS011}"><code>SHA256SUMS-0.1.1</code></a> and the manual PDF. SHA-256 <code>{SHA011}</code>. It has since been superseded, most recently by <a href="downloads.html">0.1.4.1</a>. 587 of 587 tests pass, and the motion proof reports zero dropouts compositor-on and off. If you have a 0.1 package, do not install it; the <a href="archives.html">archives page</a> says why in plain words, and the 0.1 tag was not moved to pretend otherwise.</p>
<p>Still true, and still on the front page: a hobby project, AI-assisted coding under human direction, errors expected, no warranty and no liability. There will be a bug like these again, on hardware Markhor has not met. The useful response is the one this round tried to model — reproduce it, find the root cause, add the gate that would have caught it, and write it down where users can read it.</p>""")

post("blog-markhor-0-1.html","Release","Markhor 0.1: the first tagged release",
 "What it is, how it was made, what is still broken, and why all three are stated on the front page.",
 "desktop-light.png","Markhor desktop, light", f"""
<p>Markhor 0.1, tagged on 17 December 2026, is the first release of a macOS-inspired desktop environment for Linux, X11, written in Rust. Its own framing window manager and compositor, a menu bar, a Dock that floats over maximised apps, Minder for files, Moonlight for search, Markpad, Mission Deck with Places and Hot Edges, Control Hub, Notice Center, System Settings, a login screen you can restructure, the Markhor Store, and a full set of first-party apps. One package, one extra session in your display manager; your existing desktop stays exactly where it is.</p>
<p>It is also, honestly, a December 2026 project. Before 0.1 there was a long 0.0.x series — well over two hundred numbered development versions, ending at 0.0.249 — but those were numbered steps in one intense month, not years of history, and this site will not dress them up as years. Each version has an entry in <code>STATUS.md</code> saying what changed, which proofs ran, and what was still broken.</p>
{shot("desktop-light.png","Markhor desktop, light mode","The desktop, light. A proof screenshot, not a mock-up.")}
<h2>How it was made, plainly</h2>
<p>This started as a hobby, and it is built using AI-assisted coding, human-directed by Mehtab, working as NXTSDEV. The design decisions, the testing, the screenshots that get sent back with "fix the spacing", and the final say are human. A lot of the code is written with AI assistance, then built, tested and proof-gated before it ships.</p>
<p>That belongs on the front page rather than in a footnote, because you should know what you are running. In practice it means three things. The test suite and scripted proofs are real and you can run them yourself — 586 unit tests at 0.1, plus screenshot and interaction gates. The known limits are written down instead of papered over. And there will still be bugs the proofs did not catch, especially on hardware and distributions it has not been tried on. That prediction came true the same day; see <a href="blog-markhor-0-1-1.html">what a real server caught</a>.</p>
<h2>The rules it was built under</h2>
<ul><li><strong>Tokens, not numbers.</strong> Every size, colour, radius, duration and spacing value lives in live-reloaded TOML, guarded by an audit.</li>
<li><strong>No dead toggles.</strong> A control that changes nothing is a release blocker. If hardware is absent, the tile says so.</li>
<li><strong>One balanced spacing system.</strong> Elements never touch borders — at default text, large text, and narrow windows.</li>
<li><strong>Proofs are the definition of done.</strong> Scripted gates, and a human looking at the screenshots they produce.</li>
<li><strong>Remote sessions count.</strong> Compositor-off is a first-class path, not an afterthought.</li>
<li><strong>The GUI never runs as root.</strong> Privileged work goes through polkit; Markhor never verifies or stores your password.</li></ul>
{shot("mission-deck.png","Mission Deck","Mission Deck — every window, Spaces 1–4.")}
<h2>What is still broken</h2>
<p>No greeter of its own, so the screen before login belongs to your display manager. X11 only, with no Wayland session promised. No Secret Service of its own yet. Wallpaper Span and per-display wallpapers deferred. GTK3 built-in choosers, Qt apps and ScreenCast get theme and portal integration, not a fully Markhor-drawn surface. Some hardware paths are proved by probe, fixture or simulation rather than on many real machines. The long version is <a href="blog-honest-limits.html">Honest limits</a>, and the short list lives on the <a href="releases.html">releases page</a>.</p>
{shot("start-menu.png","The Markhor menu","The Markhor menu. Its own name, its own code.")}
<h2>Try it — but install 0.1.4.1</h2>
<p><strong>Same-day update:</strong> 0.1's package had a dependency bug that made it not installable on Ubuntu, and fresh installs could show black Dock corners and hidden widgets. <a href="downloads.html">Download 0.1.4.1</a>, verify the checksum, keep your previous session installed, and back up first. If you need a desktop that never surprises you, use a mature one and try Markhor in a virtual machine. Issues are welcome, and so are fixes — finding a bug and reporting it clearly is a real contribution, not an annoyance.</p>""")


post("blog-everything-a-token.html","Design","Everything is a token",
 "Why no size, colour, radius or duration in Markhor is a number typed into a component — and what that costs.",
 "theme-editor.png","Theme Editor", f"""
<p>Most desktops let you change an accent colour and a wallpaper, then quietly stop. The radius of a card, the height of a list row, the time a menu takes to fade — those live as numbers inside components, reachable only by recompiling. Markhor's founding rule was the opposite: every visual value is a token, in live-reloaded TOML, and a number typed into a component is a bug even when it looks right. This is a retrospective on that decision, written in December 2026 with the first release out.</p>
{shot("theme-editor.png","Theme Editor in Settings","The Theme Editor edits the same tokens the files do.")}
<h2>What "everything" means here</h2>
<p>There are 232 metric tokens, generated into the customisation guide so the documentation cannot drift from the code. Colours live in the theme; radii, spacing, row heights, panel and Dock geometry, shadow and translucency, scrollbar behaviour and animation durations live in metrics. Resolution order is built-in defaults, then <code>theme.toml</code>, then <code>metrics.toml</code>, and you only write the keys you change. Save a file and the panel, Dock, menus and apps repaint within a second. No logout, no restart, no recompile.</p>
<p>An audit script guards the rule on every release. That matters more than the rule itself. Every codebase starts with good intentions; the question is what happens at version 0.0.180, at midnight, when one hard-coded 12 would finish the feature. In Markhor the audit fails, and you add a token and document it instead. The token list is the boundary of what can be customised, so keeping it complete is a release gate, not housekeeping.</p>
<h2>Why it changes the feel of the software</h2>
<p>Tokens make consistency mechanical. One spacing scale — 4, 8, 12, 16, 24 — feeds cards, rows, menus and this website, which uses the desktop's own colours and radii. When spacing was wrong during development, and it was wrong more than once, the fix was to correct the system and re-run the screenshot gates everywhere, not to nudge one app. Buttons touching borders stopped being a per-page argument and became a measurable defect class.</p>
<p>It also makes accessibility real rather than a zoom hack. Large text is larger tokens: font size, row height, padding, reduced transparency, increased contrast. Layouts are proof-tested at default text, large text and narrow windows, because a token change that clips a label is a bug the gates can catch. Compact, roomy, square and flat are all just files.</p>
{shot("settings-appearance.png","Settings, Appearance","Appearance: mode, accent, icons, text — all token-backed.")}
<h2>The honest boundary</h2>
<p>Positioning is token-level, and the guide says so plainly. You can move and resize the Dock, menu-bar items, widget stack, sidebars, panels and spacing everywhere. You cannot arbitrarily reposition elements inside an app — move Music's seek bar above the artwork, say — or invent a new layout. There is no CSS layer. If a value is not a token, it cannot be changed without code. Pretending otherwise would be the kind of fake flexibility Markhor's no-dead-toggles rule exists to prevent.</p>
<p>There are costs, too. Every component must read tokens, watch files and repaint cleanly, including compositor-off. New features take longer because new values need names, defaults and documentation. Some tokens will turn out to be wrongly grained — one value that should have been two — and fixing that is a compatibility question, not a search-and-replace. A hobby project can afford these costs precisely because nobody's deadline is attached to it.</p>
{shot("control-hub.png","Control Hub","Control Hub: same cards, same radii, same spacing scale.")}
<h2>The companion rules</h2>
<p>Tokens alone would not be enough. They sit beside: no dead toggles, so every control writes a real token; honest probes, so a Wi-Fi tile exists only when Wi-Fi does; preview with Apply and Cancel for multi-value fields, where Cancel writes nothing, byte for byte; human-readable names everywhere; and no black or white broken spaces in light, dark, compositor on or off. Each rule exists because breaking it shipped a visible defect at some point in the 0.0.x series.</p>
<p>If you take one idea from Markhor, take the audit. A design system that is only a document will drift. A design system that fails the build has a chance.</p>""")

post("blog-customisation-deep-dive.html","Guides","Customisation, deep dive",
 "Three layers — Settings, TOML, direct manipulation — plus recipes for compact, large-text and square-and-flat.",
 "settings-appearance.png","Settings, Appearance", f"""
<p>Markhor can be changed at three depths, and they all edit the same tokens. Settings is the easiest layer, TOML files in <code>~/.config/markhor/</code> are the complete one, and direct manipulation — dragging the Dock's top edge, sidebar dividers, window edges, Dock icons — is the fastest. Nothing requires a restart. This post is the tour; the <a href="guide-customisation.html">customisation guide</a> and the repository's full token table are the reference.</p>
<h2>Start with two files</h2>
<pre><code># ~/.config/markhor/theme.toml
[colors]
accent = "#ff6482"
selection = "#ff6482"</code></pre>
<pre><code># ~/.config/markhor/metrics.toml
list_row_height = 34
spacing_md = 14
dock_icon_size = 56</code></pre>
<p>Save both and watch the desktop repaint. Files are created on first write, missing files mean built-in defaults, and you only write the keys you change — so your customisation stays a small, readable diff rather than a dumped configuration database. Copying <code>~/.config/markhor/</code> is a complete backup; copying it back restores everything exactly.</p>
{shot("theme-editor.png","Theme Editor","Theme Editor: swatches, hex entry, geometry sliders, Revert.")}
<h2>The Theme Editor, and Revert</h2>
<p>Settings, Theme Editor does the same work with a mouse: click a swatch, pick a palette colour or type a hex value, drag geometry sliders, save presets. Two details matter. Revert restores the exact files from before you started editing — not an approximation, the files. Reset to defaults writes the built-in theme for the current mode and clears metric overrides, and Revert undoes that too. Experimenting is safe, which is the only way anyone actually experiments.</p>
<p>A preset is a TOML file in <code>themes/</code>, not a package. Markhor Light and Dark ship as complete theme and metrics sets, with more examples in the repository. Sharing a theme means sending a text file someone can read before they apply it.</p>
<h2>Recipes worth stealing</h2>
<p>Compact, for small screens: smaller font, 24-pixel rows, tighter spacing, a 24-pixel panel and 40-pixel Dock icons. Large text: 16-point font, 40-pixel rows, wider row padding, reduced transparency and increased contrast — Settings, Accessibility writes the same tokens if files are not your thing. Square and flat: 4-pixel window and card radii, an 8-pixel Dock radius, faint shadows and full opacity. Each recipe is a few lines, and each is proof-tested territory: the gates run at default text, large text and narrow windows.</p>
{shot("widgets.png","Desktop widgets","Widgets follow the same tokens as everything else.")}
<h2>Beyond colour: Dock, wallpaper, corners</h2>
<p>The Dock's file controls icon size, magnification, auto-hide, minimise effect and pins — and <code>reserve_space</code>, which defaults to false. That default was an owner decision worth explaining: the Dock floats over maximised apps, so a window uses the whole screen instead of stopping above a reserved band. Prefer reserved space? One toggle.</p>
<p>Wallpaper is done properly or not at all: a preview at your screen's exact aspect ratio, Fill, Fit, Stretch, Centre and Tile, All Places or This Place scope, Recents, the built-in Aurora pair, your own PNG, JPEG or WebP, solid colours and gradients. Aurora swaps with appearance; a custom wallpaper is never replaced because you switched to dark. Desktop, lock screen and screen saver read the same file. The honest gap: one wallpaper covers the whole display. Per-display wallpapers and Span need a multi-display model Markhor does not have yet, and the page says so instead of offering a toggle that lies.</p>
<p>Hot Edges assign actions to screen corners. Menu bar and Control Hub items can be shown or hidden. The login screen has its own file and, since the 0.1.2 redesign (shipped in 0.1.4), a much better design to customise — see <a href="blog-login-redesign.html">the redesign post</a>.</p>
{shot("login-settings.png","Login Screen settings","Login Screen: position, column, clock, field, mark — live preview.")}
<h2>Where it stops</h2>
<p>Token-level, as the guide states. No CSS layer, no rearranging elements inside an app, no inventing layouts. If a value is not among the 232 metric tokens or the theme colours, changing it means code — and a pull request adding the token, documented, is a genuinely welcome contribution.</p>""")

post("blog-apps-tour.html","Desktop","The apps tour",
 "Nineteen first-party apps, local files first, no accounts — what each one really does and where it stops.",
 "notes-app.png","Notes app", f"""
<p>A desktop with a window manager and no apps is a demo. Markhor ships nineteen first-party apps — {APPS} — plus a terminal that splits. The shared rules: local files first, no account to create, no telemetry, global menus in the menu bar, and honest empty states instead of fake content. This tour covers the ones you will touch daily, with the limits included.</p>
{shot("minder.png","Minder file manager","Minder: tabs, four views, tags, Quick Peek.")}
<h2>Minder and Moonlight</h2>
<p>Minder is the file manager: tabs, icon, list, column and gallery views, tags, smart folders, Quick Peek previews, a real freedesktop Trash that restores to original paths, and drag and drop. Moonlight is the search box that also does arithmetic. Type <code>2+3*4</code>, <code>10 km to mi</code> or <code>100 c to f</code> and the answer is the top result, from a real recursive-descent calculator rather than an eval. The same box searches applications, files in your home directory, notes and contacts.</p>
{shot("moonlight.png","Moonlight search","Moonlight — apps, files, notes, contacts, sums.")}
<h2>Notes, Calendar, Reminders</h2>
<p>Notes are real Markdown files with autosave, folders and nested subfolders, search, checklists, tables and inline images — rendered styled, stored plain, so your notes outlive the app. Calendar has Day, Week, Month and Year views, all-day and multi-day events, ICS import and export, and alarms that fire even when the app is closed, because the session checks. Reminders adds nested subtasks, tags, repeats and smart lists. The limits are stated in the feature matrix: no cloud sync, no CalDAV, no location reminders, because Markhor has no account system or location service and will not fake either.</p>
{shot("calendar-app.png","Calendar app","Calendar — local store, ICS in and out.")}
<h2>Weather, Calculator, Store</h2>
<p>Weather uses Open-Meteo with no API key: current conditions, hourly and multi-day forecasts, radar tiles over OpenStreetMap, and severe alerts where a free feed exists — for US places, via the National Weather Service. Elsewhere it says alerts are unavailable rather than inventing them, and offline it shows its cache honestly. Calculator keeps a persistent history and a Convert mode; currency rates come from keyless public sources, cached with their dates labelled, never guessed.</p>
<p>The Markhor Store is apt and PackageKit underneath. The GUI never runs as root: privileged work goes through polkit, in Markhor's own authentication sheet, and your password goes only to polkit's helper. Previews list what will actually change.</p>
{shot("weather-app.png","Weather app","Weather — no key, no account, honest offline state.")}
<h2>The rest of the shelf</h2>
<p>Music plays a local library with playlists and a ten-band equaliser. Photos, Player, Podcasts and Voice Notes cover media without a streaming account. Contacts, Maps, Clock, Preview, Screenshot, Fonts, Sticky Notes and Widgets fill the corners. The terminal splits side by side or stacked, each pane opening where you already are; without tmux it opens as a single pane and says so. <code>markhorctl</code> scripts the session over IPC, and plugins are supervised processes, restarted if they crash.</p>
{shot("store-app.png","Markhor Store","The Store. apt underneath, polkit for privilege.")}
<h2>What the apps are not</h2>
<p>They are not clones of anyone's cloud suite, and the per-app feature matrix in the repository lists every gap with a technical or legal reason — a row with no reason is treated as a defect. Your existing X11 applications run alongside them; Markhor is a session, not a walled garden. If an app is too basic for your work, use yours, and tell us what was missing.</p>""")


post("blog-honest-limits.html","Desktop","Honest limits: X11, the greeter, your hardware",
 "Everything Markhor does not do yet, in one place, before you spend an evening finding out.",
 "desktop-dark-comp-off.png","Markhor dark, compositor off", f"""
<p>Small projects usually bury this page. Markhor puts it in the blog, links it from the home page, and repeats the short version on the releases page — because a hobby desktop that hides its limits wastes other people's evenings. Everything below is true of 0.1.4.1, the current download, unless it says otherwise.</p>
<h2>X11 only</h2>
<p>Markhor is an X11 session with its own window manager and compositor. It does not replace a Wayland compositor, there is no Wayland session, and none is promised. That is a scope decision, not an oversight: one person, one display protocol, done as well as possible. The upside is a genuinely good compositor-off path — remote and virtual sessions render cleanly, with their own proof screenshots — and mature tooling underneath. The downside is real too: if your distribution or hardware has moved to Wayland-only, Markhor is not for that machine today.</p>
{shot("desktop-dark-comp-off.png","Desktop, dark, compositor off","Compositor off, as in a remote session. First-class, tested.")}
<h2>No greeter of its own</h2>
<p>The customisable login screen you see in screenshots is Markhor's PAM lock screen. The screen before you log in still belongs to your display manager — LightDM will look like LightDM. Opt-in styling files ship in <code>/usr/share/markhor/greeter</code>, never auto-applied, and not yet tested against a live LightDM or xrdp. An own greeter is a recorded plan, not a shipped feature, and this site will not blur that line for a prettier screenshot.</p>
{shot("lock-dark.png","Lock screen, dark","The PAM lock screen. The greeter before it is not ours yet.")}
<h2>Secrets, choosers, portals</h2>
<p>There is no Markhor Secret Service yet — an owner decision to do it properly or not at all. GTK3 built-in file choosers, Qt applications and ScreenCast get theme and portal integration, not a fully Markhor-drawn surface. Your apps work; they may not all look like they were born here. Wallpaper Span and per-display wallpapers are deferred because the multi-display model does not exist yet, as are login wallpaper slideshow and entrance animations.</p>
<h2>Hardware we have not met</h2>
<p>This is the big one. Brightness keys, Bluetooth, battery reporting, printers, and the polkit correct-password path on every setup are probe-, fixture- or simulation-proved on many configurations, rather than proved on a wide range of real machines. Testing has mainly happened on Debian and Ubuntu, including remote sessions. Unusual distributions, HiDPI mixes and multi-GPU machines will find bugs. The 0.1 fresh-install story — a dependency Ubuntu does not ship, black Dock corners on older Xorg — is what that looks like in practice, and it will not be the last example.</p>
<p>What the design does about it: honest probes. A Wi-Fi, Bluetooth, brightness or battery tile exists only when a probe says the hardware is really there; otherwise the tile says why not, instead of faking a toggle. If the authentication agent cannot register with polkit, the session falls back and says so in the log. If tmux is missing, the terminal is single-pane. Degradation is labelled, never disguised.</p>
{shot("control-hub.png","Control Hub","Control Hub tiles exist only when the hardware does.")}
<h2>Scale, support and promises</h2>
<p>NXTSDEV is one person's work, not a company with a support desk. No employees, no telemetry, no account, no support contract, no long-term-support branch, no promised dates. No user counts or download figures are claimed, because there are none worth claiming. The code is built with AI-assisted coding under human direction, tested and proof-gated, and there will still be bugs the proofs did not catch. It is provided as-is, without warranty, with no liability — the full notice is on the <a href="licence.html">licence page</a> and it means what it says.</p>
<h2>So should you install it?</h2>
<p>If you run Debian or Ubuntu on X11, can keep your current session beside it, and enjoy young software: yes, and please report what breaks, with version, distribution, compositor state and a screenshot. If the machine must never surprise you: use a mature desktop, and try Markhor in a virtual machine. Both answers are fine. The only bad outcome is installing it expecting something this page told you it is not.</p>""")

post("blog-the-names.html","Project","Close but ours: the markhor and the names",
 "Why a familiar desktop needed its own animal, its own vocabulary, and no one else's assets.",
 "markpad.png","Markpad app grid", f"""
<p>Markhor spent most of December 2026 under an earlier working name, with feature names borrowed from the desktop that inspired it. That is normal for a private hobby build and wrong for a public release. Before 0.1, the project was renamed properly — product, features, configuration paths, package — and this retrospective explains the thinking, because names are where honesty in a look-alike project either happens or does not.</p>
<h2>The animal</h2>
<p>The markhor is the spiral-horned wild goat of the Hindu Kush and the national animal of Pakistan: an animal that climbs where other things do not. For a desktop built by Mehtab, working as NXTSDEV, it said the right things at once — local, distinctive, slightly improbable, and nobody's trademark. The logo is a leaping markhor in a circle, drawn for this project, in light and white variants that the README, website, lock screen and About page all share. It is not a fruit, it is not a parody of a fruit, and it does not need you to think of anything else to work.</p>
{shot("about-light.png","Settings About, light","About: the mark, the version, the licence.")}
<h2>Close but ours</h2>
<p>Feature names follow one rule: familiar enough to use on day one, ours enough to be honest. Minder looks after your files. Moonlight is the search that finds things in the dark, and does arithmetic. Markpad is the app grid. Mission Deck shows every window; Places are workspaces; Hot Edges are screen corners that do something. Control Hub holds the status tiles, Notice Center the notifications, Quick Peek the preview, the Magic Lamp the minimise effect, and the Markhor Store installs software. Sticky Notes and Voice Notes say exactly what they are.</p>
<p>Notice what the names avoid. None is another company's product name with a letter changed. None claims compatibility it does not have. A new user can guess what Minder does; nobody can reasonably think Apple made it. That gap — guessable, not confusable — is the whole craft.</p>
{shot("markpad.png","Markpad","Markpad. You know what it does; you know whose it is.")}
<h2>The legal part, in plain words</h2>
<p>Markhor is an independent open-source project by NXTSDEV. It is not affiliated with, endorsed by, or sponsored by Apple Inc. macOS is a trademark of Apple Inc., mentioned on this site only to describe what inspired the design. Markhor contains no Apple code, artwork, fonts or assets — not in the desktop, not in the manual, not here. Bundled third-party assets, like the WhiteSur and MacTahoe icon themes, Lucide icons and Inter, keep their own licences and are credited with pinned commits and hashes in the repository.</p>
<p>Design inspiration is not a secret and does not need to be. Traffic-light titlebars, a menu bar, a Dock: these are ideas, implemented from scratch in Rust, with our own tokens, spacing and behaviour — including decisions the inspiration would not make, like a Dock that floats over maximised apps by default and 232 user-editable metric tokens.</p>
{shot("notice-center.png","Notice Center","Notice Center, from the clock.")}
<h2>Renames have a cost, paid properly</h2>
<p>A rename that strands early users' configuration is vanity. Markhor copies configuration and data from the pre-rename builds across automatically on first start, rewrites old binary names inside config files, leaves the old directories untouched, and overwrites nothing already in the new ones. The package declares the old name in <code>Provides</code>, <code>Replaces</code> and <code>Conflicts</code> so apt can sort it out. The proof gates assert the migration, because "should migrate" is not a feature.</p>
<p>The result is a project that can be described in one honest sentence: a macOS-inspired desktop for Linux, named for a Pakistani wild goat, built from scratch. Everything else on this site is detail.</p>""")

post("blog-roadmap-contributing.html","Project","Roadmap, without the promises",
 "Fixes from real use first, a greeter when it is ready, and how to help without writing Rust.",
 "mission-deck.png","Mission Deck", f"""
<p>There is no published date for 0.2, and this post will not invent one. Markhor is one person's hobby project, released for the first time on 17 December 2026, with 0.1.1 the same day, 0.1.4 on 23 December and 0.1.4.1 on 24 December. A roadmap with quarters and commitments would be fiction. What can be stated honestly is the order of work, the known gaps it is aimed at, and the gates anything must pass before it is called done.</p>
<h2>First: fixes from real use</h2>
<p>0.1.1 existed because a real server caught what seeded proofs missed. Expect more of that, on hardware and distributions Markhor has not met, and expect it to outrank features. The standing release routine now includes a fresh-home proof from the release package, dependency checks on Debian and Ubuntu, an install on the test server, and updating every surface — website, README, manual, release notes — together. The owner's playtest remains the acceptance gate; a release never claims acceptance it has not been given.</p>
{shot("settings-appearance.png","Settings, Appearance","Settings depth came from playtests, not a roadmap.")}
<h2>The named gaps</h2>
<ul><li><strong>An own greeter.</strong> Today the pre-login screen belongs to your display manager, with opt-in styling files not yet live-tested. The plan is recorded; the lock screen shows the design language it would use.</li>
<li><strong>A Secret Service</strong> of its own, done properly or not at all.</li>
<li><strong>Multi-display model</strong>, which unlocks per-display wallpapers and Span honestly, instead of as toggles that lie.</li>
<li><strong>Login slideshow and entrance animations</strong>, deferred from the login work and stated as deferred.</li>
<li><strong>Hardware breadth:</strong> brightness, Bluetooth, printers, battery and polkit paths proved on more real machines, fewer fixtures.</li></ul>
<p>Not on the list: a Wayland session, accounts, telemetry, a paid edition, or AI features bolted onto the desktop. A separate Markhor OS exists as its own project with its own site; this site is the desktop.</p>
{shot("calculator.png","Calculator","Small apps, finished properly, beat big promises.")}
<h2>Contributing without writing Rust</h2>
<p>Test on real hardware — a clear report from a machine Markhor has never met is worth more than a feature. Share a theme; a preset is a TOML file, and readable-in-both-modes is the bar. Fix documentation where it made you guess. Screenshot defects with version and text size noted; spacing arguments end quickly with a picture.</p>
<p>For code: branch from <code>dev</code>, pull request to <code>dev</code>, one change per request, and say how you tested it. Tokens, not numbers. No dead toggles, no faked readings. One spacing system, measured in screenshots. The GUI never runs as root. No Apple code, artwork, fonts or assets, ever. A sensible first change is a token, not a subsystem: add or adjust a metric, document it, run the nearest proofs, and look at the screenshots at default text, large text and a narrow window.</p>
{shot("theme-editor.png","Theme Editor","A theme is a text file. Send one.")}
<h2>How you will know</h2>
<p>Every version gets a <code>STATUS.md</code> entry with changes, proofs and known limits carried forward. Releases get a post here, a GitHub Release with checksums, and updated downloads, archives and preview pages — or the unchecked box is stated plainly. Small, honest and finished in numbered steps beats a roadmap of promises. That is the roadmap.</p>""")

# --- generate posts + index (SEO/JSON-LD handled in page()) ---
import math as _math
def _words(h): return len(re.sub(r"<[^>]+>"," ",h).split())
for _p in POSTS:
    _p["words"] = _words(_p["body"]); _p["mins"] = max(1, _math.ceil(_p["words"]/200))
    page(_p["slug"], _p["title"], _p["summary"],
      wrap(f'<article><p class="post-meta text-sm font-semibold text-msub dark:text-dsub"><span class="chip">{_p["cat"]}</span>'
           f'<time datetime="{_p['date']}">{_p['datelabel']}</time><span>· {_p["mins"]} min read · Mehtab, NXTSDEV</span></p>'
           f'<div class="mt-3">{h1(_p["title"], _p["summary"])}</div>{_p["body"]}'
           f'<p class="block-top text-sm text-msub dark:text-dsub">Screenshots on this page were re-captured on 18 December 2026 from the 0.1.4 session (Markhor Highlands default, demo user Alex), so they may show a newer desktop than the version this post describes. The current download is 0.1.4.1.</p>'
           f'<div class="card block-top"><h3>More from the blog</h3><p class="card-lead text-sm text-msub dark:text-dsub">'
           + " · ".join(f'<a class="underline" href="{q["slug"]}">{q["title"].split(":")[0]}</a>' for q in POSTS if q is not _p)
           + "</p></div></article>"),
      kind="blog", post=_p)

page("blog.html","Blog","Notes from Markhor development: releases, design rules, customisation, apps and honest limits, by NXTSDEV.",
 f'<div class="m-page">{h1("Blog","Releases, design rules and honest limits. Markhor is a December 2026 project, so these posts are dated like it — several written on release day, retrospectives labelled as such.")}'
 + chips(*sorted({p["cat"] for p in POSTS}))
 + '<div class="card-grid md:grid-cols-2 lg:grid-cols-3">'
 + "".join(f'<a class="card card-media card-link blog-card" href="{p["slug"]}">'
    f'<img src="assets/screenshots/{p["img"]}" alt="{p["alt"]}" loading="lazy" class="w-full">'
    f'<div class="card-body"><p class="text-xs font-semibold text-msub dark:text-dsub">{p["cat"]} · <time datetime="{p['date']}">{p['datelabel']}</time> · {p["mins"]} min</p>'
    f'<h2 class="card-heading text-lg font-bold tracking-tight">{p["title"]}</h2>'
    f'<p class="card-text text-sm text-msub dark:text-dsub">{p["summary"]}</p></div></a>' for p in POSTS)
 + "</div></div>")


# ---------- Guides ----------
guides = [("zap","1 · Install",".deb, checksum, session, clean removal.","guide-install.html"),
 ("palette","2 · Customisation","Tokens, presets, Theme Editor, Dock, login.","guide-customisation.html"),
 ("cpu","3 · Development","Source build, crates, IPC, plugins, proofs.","guide-development.html"),
 ("users","Contributing","Issues and pull requests to dev.","contributing.html"),
 ("file-text","Complete manual (PDF)","47 pages, A4: getting started to service and repair.","assets/markhor-manual.pdf"),
 ("globe","Blog deep dives","Tokens, customisation recipes, the apps tour.","blog.html")]
page("guides.html","Guides","Install, customise, build and contribute to Markhor — short guides plus the complete 47-page manual.",
 f'<div class="m-page">{h1("Guides","In order: install it beside your desktop, spend an evening in it, then customise.")}'
 f'<div class="card-grid sm:grid-cols-2 lg:grid-cols-3">{"".join(card(*g) for g in guides)}</div></div>')


page("guide-install.html","Install guide","Install Markhor 0.1.4.1 on Debian, Ubuntu or Raspberry Pi OS (amd64, arm64, armhf, i386), verify it, and remove it cleanly.",
 wrap(h1("Install Markhor","One package, one extra session, your current desktop untouched.")+chips("Debian / Ubuntu / Pi OS","amd64 · arm64 · armhf · i386","X11","Back up first")+f"""
<h2>Before you start</h2>
<p>Debian <strong>bookworm</strong> (12) or newer, Ubuntu 24.04+, or Raspberry Pi OS bookworm/trixie; an X11-capable display manager; and your current desktop left exactly where it is. Markhor installs as an additional session; it does not replace anything. Check your architecture with <code>dpkg --print-architecture</code> — packages exist for <code>amd64</code>, <code>arm64</code> (Pi 3/4/5/Zero 2 W, 64-bit OS), <code>armhf</code> (Pi 2/3/4/5, 32-bit OS) and <code>i386</code>. Pi 1 / Zero / Zero W cannot run it, and the ARM packages are qemu-smoke-tested, not yet run on real Pi hardware.</p>
<h2>Which X server?</h2>
<p>Most distributions still ship <strong>X.Org Server 21.1, which is our daily tested server</strong> — if that is what you have, nothing here changes your install. Markhor 0.1.4 was also <strong>tested on X.Org Server 26.1.0 (Xvfb)</strong> on 18 December 2026, built from the official tarball: full session with the compositor off and on, Dock holding its 60 Hz cadence under heavy load, a real idle-lock cycle, lock screen, Settings and cursors, with zero X protocol errors. No code change was needed, so there is no special 26.1 build to look for.</p>
<p><strong>Real hardware Xorg 26.1 is not yet tested.</strong> GPU/DRI3, DPMS, drivers and input devices cannot be exercised on Xvfb, the full Firefox/GTK/Qt daily-driver run under 26.1 has not been done, and the downloadable package was not separately tested on real 26.1 hardware. One Xvfb-only quirk was found — a fixed 1280×1024 RandR mode whatever screen size is requested; Markhor sizes off the root window, so the desktop is unaffected, though Settings → Displays on Xvfb may show the phantom mode. Arch has 26.1 in testing: if you run Markhor on real 26.1 hardware, an <a href="{GH}/issues">issue</a> either way would genuinely help. Full result and limits: <a href="{GH}/blob/dev/STATUS.md">STATUS.md</a> and the <a href="{GH}/blob/dev/docs/COMPATIBILITY.md">compatibility matrix</a>.</p>
<h2>1. Download and verify</h2>
<p>Download <code>markhor_0.1.4.1_&lt;arch&gt;.deb</code> for your architecture from the <a href="{REL0141}">v0.1.4.1 GitHub Release</a> (the <a href="downloads.html">downloads page</a> lists all four with sizes and checksums), together with <a href="{SUMS_URL}"><code>SHA256SUMS-0.1.4.1</code></a> and, if you want it, <a href="{MANUAL_URL}">the manual PDF</a>. Do not use a 0.1 package: its dependency bug made it not installable on Ubuntu. The amd64 SHA-256 — <code>{SHA}</code> — is also printed on the downloads page; check yours against it, and do not install a file whose checksum differs.</p>
<pre><code>sha256sum -c SHA256SUMS-0.1.4.1   # your package must say OK</code></pre>
<h2>2. Install</h2>
<p><strong>Quick install:</strong> one command detects your architecture, downloads the right package, verifies its SHA-256 and installs it with apt. Add <code>--dry-run</code> to preview, <code>--version 0.1.4.1</code> to pin a release, or <code>--from-source</code> to build instead.</p>
<pre><code>curl -fsSL https://raw.githubusercontent.com/mahtab2003/Markhor/dev/install.sh | sh</code></pre>

<pre><code>sudo apt install ./markhor_0.1.4.1_amd64.deb   # or _arm64 / _armhf / _i386</code></pre>
<p><strong>Raspberry Pi:</strong> Pi 4/5 — 64-bit Raspberry Pi OS plus the <code>arm64</code> package. Pi OS defaults to Wayland there; Markhor is X11, so pick <strong>Markhor</strong> in the login screen's session menu, or switch the Pi to X11 first (<code>sudo raspi-config</code> → Advanced Options → Wayland → X11), reboot, then choose Markhor. 2 GB RAM or more is comfortable.</p>
<p>Use <code>apt</code>, not plain <code>dpkg -i</code>: apt pulls the dependencies (fonts-inter, libpam, cairo/pango, librsvg2-bin, x11-xserver-utils).</p>
<h2>3. Log in</h2>
<p>Log out, open your display manager's session menu, and pick <strong>Markhor</strong>. From a TTY, <code>markhor</code> starts the supervisor. The screen before login still belongs to your display manager — Markhor has no greeter of its own yet.</p>
{shot("desktop-light.png","Markhor 0.1.4 desktop, light mode, Highlands","Markhor 0.1.4 first login: Highlands wallpaper, widgets, floating Dock. Demo user Alex.")}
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
{shot("theme-editor.png","Theme Editor in System Settings","Theme Editor — the same tokens, with a mouse.")}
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
<div class="card"><h3>The loop</h3><p class="card-lead text-sm text-msub dark:text-dsub">Token, proof, screenshot, honest limit written down. Branch <code>dev</code> only; a green exit code with an ugly screenshot is not done.</p></div>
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
 wrap(h1("Contributing","A clear bug report is a real contribution, not an annoyance.")+f"""
{chips("Branch: dev","GPL-3.0-or-later","Hobby project","Errors expected")}
<div class="card-grid md:grid-cols-2">
<div class="card"><h3>Report an issue</h3>{bullets("Version (<code>markhor --version</code>), distro, compositor on or off.","What you did, expected, got. Screenshot for anything visual.","Also with default config? Rename <code>~/.config/markhor</code> aside — never delete it.","Logs with passwords and private details removed.")}</div>
<div class="card"><h3>Pull requests</h3>{bullets("From <strong>dev</strong>, to <strong>dev</strong>. No main workflow.","One change; say how you tested it — counts, proofs, screenshots.","No build output, .debs, logs, secrets or private addresses.","Docs and known limits in the same request.")}</div>
<div class="card"><h3>Without writing Rust</h3>{bullets("<strong>Real hardware:</strong> brightness, Bluetooth, printers, battery.","<strong>Themes:</strong> a TOML file, readable in light and dark.","<strong>Docs:</strong> if a guide made you guess, the guide is wrong.","<strong>Screenshots:</strong> version and text size noted.")}</div>
<div class="card"><h3>House rules</h3>{bullets("Tokens, not numbers. One spacing system, measured.","No dead toggles, faked readings or fake success.","Preview with Apply/Cancel; human-readable names.","GUI never root. No Apple code, artwork, fonts or assets.")}</div>
</div>
<p>Full text: <a href="{GH}/blob/dev/CONTRIBUTING.md">CONTRIBUTING.md</a> · <a href="blog-roadmap-contributing.html">Roadmap, without the promises</a></p>"""))


# ---------- Donate / FAQ / Licence / About / 404 ----------
page("donate.html","Donate","Markhor donation links are not set up yet. Here is what actually helps right now.",
 wrap(h1("Donate","Honest answer first: there is nowhere to send money yet.")+f"""
<p>No donation links exist, so this page invents none. When Mehtab sets up official links they will appear here and in the repository — only there. A Markhor donation link anywhere else is not ours.</p>
<div class="card-grid sm:grid-cols-3">
{card("sparkles","Star it","How other people find a small project.",GH)}
{card("monitor","Test it","Real hardware — especially a Pi — is what 0.1.4.1 lacks most.","guide-install.html")}
{card("users","Fix something","Issues, themes, docs, code — to dev.","contributing.html")}
</div>
<div class="card block-top"><h3>If links ever appear</h3>{bullets("For test hardware and keeping builds available — not salaries, not a roadmap.","No feature held back for donors. GPL-3.0-or-later makes that impossible anyway.","Free software either way: no paid edition, nothing held back.")}</div>"""))

QA = [
 ("Where do I download it?",f"The <a class=\"underline\" href=\"{REL0141}\">v0.1.4.1 GitHub Release</a> or the <a class=\"underline\" href=\"downloads.html\">downloads page</a>: four packages (amd64, arm64, armhf for Raspberry Pi, i386), <a class=\"underline\" href=\"{SUMS_URL}\">SHA256SUMS-0.1.4.1</a> and the <a class=\"underline\" href=\"{MANUAL_URL}\">manual PDF</a>. amd64 is {SIZE}, SHA-256 <code class=\"break-all\">{SHA}</code>. Not 0.1, 0.1.1 or 0.1.4 — all superseded."),
 ("Does it run on a Raspberry Pi?","Packages exist: arm64 for Pi 3/4/5/Zero 2 W with a 64-bit OS, armhf for Pi 2/3/4/5 with a 32-bit OS. Pi 1/Zero/Zero W cannot run it. Honest limit: the ARM packages are cross-built and qemu-smoke-tested, not yet run on real Pi hardware — if you try it, keep your existing session and report what happens."),
 ("Is it stable?","No. 0.1.4.1 is a first release series of a hobby project — audited and proof-tested (676 tests), but expect rough edges, especially on hardware it has not met. Keep your previous session."),
 ("Does it support Wayland?","No. X11 only, its own window manager and compositor. No Wayland session is promised."),
 ("Does it work with X.Org Server 26.1?","Tested on X.Org Server 26.1.0 (Xvfb), 18 December 2026, with 0.1.4 unmodified: full session compositor off and on, Dock, idle lock, zero X protocol errors, no code change needed. Real hardware Xorg 26.1 is not yet tested — most distros still ship 21.1, which is our daily tested server. Details in the install guide."),
 ("Which distros?","Debian bookworm or newer, Ubuntu 24.04+, Raspberry Pi OS bookworm/trixie — .deb packages for amd64, arm64, armhf and i386. Testing mainly happened on Debian/Ubuntu amd64. Build from source elsewhere; expect bugs, please report them."),
 ("Is there a Markhor operating system?","Yes — Markhor OS, a Debian-based distro with Markhor as its desktop, is its own project at markhor-os.nxtsdev.com. This site is the desktop itself, which you can also install on your existing Debian/Ubuntu/Pi OS."),
 ("Is this affiliated with Apple?","No. Independent, by NXTSDEV; not affiliated with, endorsed by, or sponsored by Apple Inc. No Apple code, artwork, fonts or assets."),
 ("Was it written by AI?","Partly, stated plainly: AI-assisted coding, human-directed by Mehtab. Design, testing and the final say are human; run the tests and proofs yourself."),
 ("Will it replace my current desktop?","No. An extra session in your display manager. Removing it leaves your configuration alone."),
 ("Why does login still look like LightDM?","No own greeter yet. The customisable screen is the PAM lock screen; opt-in styling ships in /usr/share/markhor/greeter, never auto-applied."),
 ("Can I change how it looks?","Almost everything: 232 metric tokens plus theme colours, live-reloaded, with a Theme Editor. See the customisation guide."),
 ("Remote or virtual session?","Yes, tested on purpose. Compositor-off is first-class; comp_mode in ~/.config/markhor/wm.toml takes auto, on or off."),
 ("What if a component crashes?","The supervisor restarts it — many small processes, plugins included. Not a promise nothing can go wrong."),
 ("Where is my configuration?","Plain TOML in ~/.config/markhor/, data in ~/.local/share/markhor/. Copying the config directory is a complete backup."),
 ("Can I use my own apps?","Yes. Existing X11 apps run in it; the Store uses apt/PackageKit. GTK3 choosers, Qt and ScreenCast get theme/portal integration, not a fully Markhor-drawn surface."),
 ("How much does it cost?","Nothing. GPL-3.0-or-later, no paid edition. Donation links are not set up yet."),
]
page("faq.html","FAQ","Is Markhor stable, does it do Wayland, is there an OS, was it AI-assisted — answered honestly.",
 f'<div class="m-page">{h1("Questions","Short answers, including the ones that are no.")}<div class="card-grid">'
 + "".join(f'<details class="card"><summary class="cursor-pointer font-semibold">{q}</summary><p class="card-lead text-msub dark:text-dsub">{a}</p></details>' for q,a in QA)
 + f'</div><p class="block-top text-sm text-msub dark:text-dsub">Longer version: <a class="underline" href="blog-honest-limits.html">Honest limits</a>.</p></div>',
 kind="faq", qa=QA)

page("licence.html","Licence and credits","Markhor is GPL-3.0-or-later. WhiteSur, MacTahoe, Lucide, Feather, Bootstrap Icons and Inter credits.",
 wrap(h1("Licence and credits")+f"""
<p>Markhor's code, artwork, wallpapers, icons and logo: <strong>GPL-3.0-or-later</strong>, © NXTSDEV and contributors. This website: GPL-3.0. Bundled assets keep their own licences.</p>
<table><tr><th>Project</th><th>Author</th><th>Licence</th></tr>
<tr><td><a href="https://github.com/vinceliuice/WhiteSur-icon-theme">WhiteSur icon theme</a></td><td>Vince Liuice</td><td>GPL-3.0</td></tr>
<tr><td><a href="https://github.com/vinceliuice/MacTahoe-icon-theme">MacTahoe icon theme</a></td><td>Vince Liuice</td><td>GPL-3.0</td></tr>
<tr><td><a href="https://github.com/vinceliuice/WhiteSur-cursors">WhiteSur cursors</a></td><td>Vince Liuice</td><td>GPL-3.0</td></tr>
<tr><td><a href="https://github.com/lucide-icons/lucide">Lucide icons</a></td><td>Lucide Contributors</td><td>ISC</td></tr>
<tr><td><a href="https://github.com/feathericons/feather">Feather icons</a></td><td>Cole Bemis</td><td>MIT</td></tr>
<tr><td><a href="https://github.com/twbs/icons">Bootstrap Icons</a></td><td>The Bootstrap Authors</td><td>MIT</td></tr>
<tr><td><a href="https://github.com/rsms/inter">Inter</a> (system font)</td><td>Rasmus Andersson</td><td>SIL OFL 1.1</td></tr>
<tr><td>Rust dependencies</td><td>crates.io authors</td><td>MIT / Apache-2.0 / BSD / Zlib, others</td></tr></table>
<p>No sounds, fonts or third-party source bundled. Pinned commits and hashes: <a href="{GH}/blob/dev/THIRD_PARTY.md">THIRD_PARTY.md</a>. This site: Lucide subset (ISC), Markhor's own art, Tailwind CSS (MIT) at build time.</p>
<h2>No warranty and no liability</h2>
{LEGAL}
<p><a href="{MANUAL_URL}"><strong>Complete manual (PDF)</strong></a> — 47 pages for 0.1.4.1, licence and no-liability terms included.</p>
<h2>Disclaimer</h2>
<p>Independent open-source project by NXTSDEV, not affiliated with, endorsed by, or sponsored by Apple Inc. macOS and other Apple names are trademarks of Apple Inc., mentioned only to describe inspiration. Third-party names in credited icon themes belong to their owners.</p>"""))

page("about.html","About NXTSDEV","Markhor is made by Mehtab, NXTSDEV — a hobby desktop, human-directed, AI-assisted.",
 wrap(h1("About","Markhor is made by Mehtab, working as NXTSDEV.")+f"""
{stats(("Dec 2026","started, and released"),("0.0.249","development versions first"),("1","person, no support desk"),("0","telemetry, accounts, ads"))}
<div class="card-grid md:grid-cols-2">
<div class="card"><h3>Why</h3><p class="card-lead text-sm leading-relaxed text-msub dark:text-dsub">A hobby question: could one person build the desktop they actually wanted — familiar, calm, customisable to the last radius — instead of theming someone else's? The markhor, Pakistan's national animal, climbs where other things do not.</p></div>
<div class="card"><h3>How</h3><p class="card-lead text-sm leading-relaxed text-msub dark:text-dsub">AI-assisted coding, human-directed. Design, testing and the final say are human; code must survive tests, screenshot gates, spacing audits and a person saying no. Known limits are published, not smoothed over.</p></div>
</div>
<h2>Find the project</h2>
<ul><li><a href="{GH}">github.com/mahtab2003/Markhor</a> — branch <code>dev</code></li>
<li><a href="{GH}/issues">Issues</a> · <a href="contributing.html">Contributing</a> · <a href="blog-the-names.html">Why the names?</a></li></ul>
<p>No user counts, downloads or testimonials claimed — there are none to claim yet. GPL-3.0-or-later, so it can outlive its author's interest.</p>"""))


page("404.html","Page not found","That page is not here.",
 f'<div class="m-page text-center"><img src="assets/logo/markhor-circle.svg" alt="" class="mx-auto h-24 w-24 dark:hidden"><img src="assets/logo/markhor-circle-white.svg" alt="" class="mx-auto hidden h-24 w-24 dark:block">'
 f'<h1 class="mt-6 text-4xl font-bold tracking-tight">This Place is empty.</h1><p class="mt-3 text-msub dark:text-dsub">That page does not exist — or does not exist yet.</p>'
 f'<div class="mt-8 flex flex-wrap justify-center gap-3"><a class="{BTN}" href="index.html">Home</a><a class="{BTN2}" href="downloads.html">Downloads</a></div></div>')
make_assets()
print("built", len(PAGES), "pages")
