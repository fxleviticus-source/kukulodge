#!/usr/bin/env python3
"""Generates the Kuku Royal Lodge static site from config/site.json.
Run:  python3 build.py"""
import json, html, os, re, urllib.parse
ROOT = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(ROOT, "config", "site.json"), encoding="utf-8"))
E = html.escape
NAME = C["name"]
ICON = {
 "pin": '<svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "phone": '<svg viewBox="0 0 24 24"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.3.2 2.5.6 3.6a1 1 0 0 1-.25 1z"/></svg>',
 "mail": '<svg viewBox="0 0 24 24"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm9 7.2L4.4 7H19.6zM4 9v8h16V9l-8 5.4z"/></svg>',
 "wa": '<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.2-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .5l-.4.6-.3.4c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.6-.1l2 1c.3.1.5.2.5.4.1.2.1.8-.1 1.4z"/></svg>',
 "fb": '<svg viewBox="0 0 24 24"><path d="M13.5 22v-8.2h2.8l.5-3.3h-3.3V8.4c0-.9.4-1.7 1.8-1.7h1.6V3.8c-.3 0-1.3-.2-2.4-.2-2.5 0-4.1 1.5-4.1 4.2v2.7H7.6v3.3h2.8V22z"/></svg>',
 "ig": '<svg viewBox="0 0 24 24"><path d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm0 2a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3V7a3 3 0 0 0-3-3zm5 3.5A4.5 4.5 0 1 1 7.5 12 4.5 4.5 0 0 1 12 7.5zm0 2A2.5 2.5 0 1 0 14.5 12 2.5 2.5 0 0 0 12 9.5zM17.3 5.8a1.1 1.1 0 1 1-1.1 1.1 1.1 1.1 0 0 1 1.1-1.1z"/></svg>',
 "bed": '<svg viewBox="0 0 24 24"><path d="M3 7h2v6h14v-2a3 3 0 0 0-3-3h-5v5H5V7H3zm-1 8h20v5h-2v-2H4v2H2zm4-5.2A1.8 1.8 0 1 1 7.8 11 1.8 1.8 0 0 1 6 9.8z"/></svg>',
 "fork": '<svg viewBox="0 0 24 24"><path d="M7 2v8a2 2 0 0 0 2 2v10h2V12a2 2 0 0 0 2-2V2h-1.5v6H11V2H9.5v6H8.5V2zm10 0c-2 1.5-3 4-3 7v4h3v9h2V2z"/></svg>',
 "glass": '<svg viewBox="0 0 24 24"><path d="M5 3h14l-1 8a5 5 0 0 1-4 4.9V20h3v2H7v-2h3v-4.1A5 5 0 0 1 6 11zm2.2 2 .5 4h8.6l.5-4z"/></svg>',
 "car": '<svg viewBox="0 0 24 24"><path d="M5 11l1.6-4.6A2 2 0 0 1 8.5 5h7a2 2 0 0 1 1.9 1.4L19 11a2 2 0 0 1 2 2v5h-2v-2H5v2H3v-5a2 2 0 0 1 2-2zm2.2 0h9.6l-1-3H8.2zM7 13.2A1.3 1.3 0 1 0 8.3 14.5 1.3 1.3 0 0 0 7 13.2zm10 0a1.3 1.3 0 1 0 1.3 1.3A1.3 1.3 0 0 0 17 13.2z"/></svg>',
 "clock": '<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 1 0 10 10A10 10 0 0 0 12 2zm1 5v5.4l4 2.4-1 1.7-5-3V7z"/></svg>',
 "chev": '<svg viewBox="0 0 24 24"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 "wifi": '<svg viewBox="0 0 24 24"><path d="M12 18.5a1.8 1.8 0 1 1 0 3.6 1.8 1.8 0 0 1 0-3.6zM12 13c2 0 3.8.8 5.1 2.1l-1.5 1.5A5.4 5.4 0 0 0 12 15.1c-1.5 0-2.8.6-3.6 1.5L6.9 15.1A7.5 7.5 0 0 1 12 13zm0-5c3.4 0 6.4 1.4 8.5 3.6L19 13.1A10.7 10.7 0 0 0 12 10c-2.7 0-5.2 1-7 3.1L3.5 11.6A12.8 12.8 0 0 1 12 8z"/></svg>',
}

SUN = '<svg class="%s" viewBox="0 0 100 100" aria-hidden="true"><defs><linearGradient id="sg%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFB547"/><stop offset="1" stop-color="#FE9606"/></linearGradient></defs><g stroke="#EA9A25" stroke-width="5" stroke-linecap="round"><path d="M50 6v10M50 84v10M6 50h10M84 50h10M19 19l7 7M74 74l7 7M81 19l-7 7M26 74l-7 7"/></g><circle cx="50" cy="50" r="22" fill="url(#sg%s)"/></svg>'
def sun(cls, i): return SUN % (cls, i, i)
def ico(n): return ICON[n]
def pretty(p): return (p[:4] + " " + p[4:6] + " " + p[6:9] + " " + p[9:]) if p else ""
def wa_link(text="Hello Kuku Royal Lodge! I would like to make an enquiry."):
    return "https://wa.me/%s?text=%s" % (C["wa"], urllib.parse.quote(text))
def maps_q(): return urllib.parse.quote_plus(C["address"] + ", Zambia")
DIRECTIONS = "https://www.google.com/maps/search/?api=1&query=" + maps_q()

def u(key, w=800): return "https://images.unsplash.com/%s?auto=format&fit=crop&q=72&w=%d" % (C["images"][key]["id"], w)
def img(key, ar="4/3", eager=False, sizes="(min-width:1000px) 33vw,(min-width:700px) 50vw,100vw", alt=None, cls=""):
    im = C["images"][key]
    ss = ", ".join("%s %dw" % (u(key, w), w) for w in (480, 800, 1200, 1800))
    return ('<div class="ph %s" style="--ar:%s"><img src="%s" srcset="%s" sizes="%s" alt="%s" %s decoding="async" width="800" height="600" onerror="this.parentNode.classList.add(\'noimg\')"></div>'
            % (cls, ar, u(key, 800), ss, sizes, E(alt if alt is not None else im["alt"]), 'fetchpriority="high"' if eager else 'loading="lazy"'))
def bg_img(key): return img(key, ar="auto", eager=True, sizes="100vw")

NAV = [("index.html", "Home"), ("rooms.html", "Rooms"), ("facilities.html", "Facilities"), ("dining.html", "Dining"),
       ("events.html", "Events"), ("around-ndola.html", "Around Ndola"), ("gallery.html", "Gallery"), ("contact.html", "Contact")]

def wordmark(): return '<span class="bname"><b>Kuku Royal</b><i>Lodge &middot; Ndola</i></span>'

def header(page):
    items = "".join('<li><a class="nl" href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if h == page else "", l) for h, l in NAV)
    return ('<div class="scrim"></div><header class="site-header"><div class="wrap head-in">'
            '<a class="brand" href="index.html" aria-label="Kuku Royal Lodge, home">%s%s</a>'
            '<nav class="nav" id="nav" aria-label="Main"><ul>%s</ul><button class="btn btn-primary nav-cta" type="button" data-enquire="1">Enquire now</button></nav>'
            '<button class="btn btn-primary btn-sm head-cta" type="button" data-enquire="1">Enquire now</button>'
            '<button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="nav"><span></span></button>'
            '</div></header>') % (sun("mark", "h"), wordmark(), items)

def enq_form(cls="enq", hero=False):
    p = [cls] * 9
    return ('<form class="%s" novalidate><input type="hidden" name="lodge" value="kuku">'
            '<div class="f"><label for="%s-a">Check-in</label><input id="%s-a" name="cin" type="date"></div>'
            '<div class="f"><label for="%s-b">Check-out</label><input id="%s-b" name="cout" type="date"></div>'
            '<div class="f"><label for="%s-r">Room</label><select id="%s-r" name="room"><option value="Economy Double">Economy</option><option value="Executive Double">Executive</option></select></div>'
            '<div class="f"><label for="%s-g">Guests</label><select id="%s-g" name="guests"><option>1</option><option selected>2</option></select></div>'
            '<button class="btn btn-wa" type="submit">%s Send on WhatsApp</button>%s</form>') % (
        cls, cls, cls, cls, cls, cls, cls, cls, cls, ICON["wa"],
        "" if hero else '<p class="small">This opens WhatsApp with your dates ready to send. It is an enquiry, not a confirmed booking.</p>')

def footer():
    links = "".join('<li><a href="%s">%s</a></li>' % (h, l) for h, l in NAV)
    contact = '<li>%s</li>' % E(C["address"])
    if C["phone"]: contact += '<li><a href="tel:%s">%s</a></li>' % (C["phone"], pretty(C["phone"]))
    if C["email"]: contact += '<li><a href="mailto:%s">%s</a></li>' % (C["email"], C["email"])
    contact += '<li><a target="_blank" rel="noopener" href="%s">Get directions</a></li>' % DIRECTIONS
    soc = ""
    if C["social"]["facebook"]: soc += '<a href="%s" target="_blank" rel="noopener" aria-label="Facebook">%s</a>' % (C["social"]["facebook"], ICON["fb"])
    if C["social"]["instagram"]: soc += '<a href="%s" target="_blank" rel="noopener" aria-label="Instagram">%s</a>' % (C["social"]["instagram"], ICON["ig"])
    soc = '<div class="soc">%s</div>' % soc if soc else ""
    bar = '<button class="btn btn-primary" type="button" data-enquire="1">Enquire</button>'
    bar += '<a class="btn btn-call" href="%s" target="_blank" rel="noopener">%s Directions</a>' % (DIRECTIONS, ICON["pin"])
    if C["phone"]: bar += '<a class="btn btn-call" href="tel:%s">%s Call</a>' % (C["phone"], ICON["phone"])
    if C["wa"]: bar += '<a class="btn btn-wa" href="%s" target="_blank" rel="noopener" aria-label="WhatsApp">%s WhatsApp</a>' % (wa_link(), ICON["wa"])
    return ('<footer class="foot"><div class="wrap"><div class="foot-grid">'
            '<div><div class="fbrand">%s%s</div><p>A calm place to stay in Kansenshi, Ndola, on the Copperbelt.</p>%s</div>'
            '<div><h4>Explore</h4><ul>%s</ul></div><div><h4>Find us</h4><ul>%s</ul></div></div>'
            '<div class="legal"><span>&copy; Kuku Royal Lodge. All rights reserved.</span>'
            '<span>Preview website by Nova Web Studio. Photos shown are free-licence stock images (Unsplash) and are not photos of Kuku Royal Lodge; see <a href="gallery.html#credits">credits</a>.</span></div></div></footer>'
            '<div class="mbar">%s</div>') % (sun("mark", "f"), wordmark(), soc, links, contact, bar)

def dialogs():
    note = "" if C["wa"] else ""
    return ('<dialog id="enqDlg" aria-labelledby="enqT"><div class="sheet"><button class="close" type="button" data-close aria-label="Close">&times;</button>'
            '<p class="eyebrow">Enquire</p><h2 id="enqT">Plan your stay</h2><p class="lead" style="font-size:.95rem;margin:0">Choose your dates and room. We will reply on WhatsApp.</p>%s</div></dialog>'
            '<dialog id="lbDlg" aria-label="Photo viewer"><div class="lb"><button class="x" type="button" data-close aria-label="Close">&times;</button><button class="pv" type="button" aria-label="Previous">&#8249;</button>'
            '<figure style="margin:0;text-align:center"><img src="" alt=""><figcaption></figcaption></figure><button class="nx" type="button" aria-label="Next">&#8250;</button></div></dialog>') % enq_form("enq")

def jsdata():
    d = {"email": C["email"], "main_wa": C["wa"], "phone": C["phone"], "rooms": [], "included": C["included"],
         "branches": [{"slug": "kuku", "name": NAME, "wa": C["wa"], "phone": C["phone"]}]}
    return "<script>window.GD=%s;</script>" % json.dumps(d)

def lodging_ld():
    d = {"@context": "https://schema.org", "@type": "LodgingBusiness", "name": NAME, "description": C["tagline"],
         "address": {"@type": "PostalAddress", "streetAddress": C["address"], "addressLocality": "Ndola", "addressCountry": "ZM"}}
    if C["phone"]: d["telephone"] = C["phone"]
    if C["email"]: d["email"] = C["email"]
    sa = [v for v in C["social"].values() if v]
    if sa: d["sameAs"] = sa
    return '<script type="application/ld+json">%s</script>' % json.dumps(d)

def page(fname, title, desc, body, active=None, ld="", welcome=False):
    wel = ""
    if welcome:
        letters = "".join('<span class="l" style="--i:%d">%s</span>' % (i, ch) if ch != " " else '<span class="sp"></span>' for i, ch in enumerate("KUKU ROYAL"))
        wel = ('<div class="welcome" id="welcome" aria-hidden="true"><div class="w-glow"></div>'
               '<div class="w-stage"><div class="w-sunwrap">%s</div>'
               '<div class="w-horizon"><div class="w-rays"></div><div class="w-line"></div></div>'
               '<div class="w-text"><p class="w-name">%s</p><p class="w-sub">Lodge</p><p class="w-tag">Kansenshi &middot; Ndola &middot; Copperbelt</p></div></div>'
               '<div class="w-count">000</div><div class="w-flood"></div><button class="w-skip" type="button">Skip</button></div>') % (sun("w-sun", "w"), letters)
    head = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            '<title>%s</title><meta name="description" content="%s">'
            '<meta property="og:type" content="website"><meta property="og:site_name" content="Kuku Royal Lodge"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:image" content="assets/img/og-image.jpg">'
            '<meta name="theme-color" content="#FBF4E6"><link rel="icon" href="assets/img/favicon.png" type="image/png">'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="preconnect" href="https://images.unsplash.com">'
            '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;0,9..144,700;1,9..144,500;1,9..144,600&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
            '<link rel="stylesheet" href="css/style.css">%s'
            '<script>try{if(%s&&!sessionStorage.gdw&&!matchMedia("(prefers-reduced-motion:reduce)").matches){document.documentElement.classList.add("wel")}}catch(e){}</script>'
            '<noscript><style>.reveal{opacity:1!important;transform:none!important}.welcome{display:none!important}.nav{position:static;transform:none;visibility:visible;height:auto;width:auto;padding:10px}.menu-btn{display:none}</style></noscript>'
            '</head><body>') % (E(title), E(desc), E(title), E(desc), ld, "true" if welcome else "false")
    out = head + wel + header(active or fname) + '<main id="main">' + body + "</main>" + footer() + dialogs() + jsdata() + '<script src="js/main.js"></script></body></html>'
    open(os.path.join(ROOT, fname), "w", encoding="utf-8").write(out)

def phero(h1, sub, key, crumb):
    return ('<section class="page-hero"><div class="bg">%s</div><div class="wrap"><p class="crumbs"><a href="index.html">Home</a> / %s</p><h1>%s</h1><p class="sub-p">%s</p></div></section>') % (bg_img(key), crumb, h1, sub)

def cta_band(h="Ready to stay with us?", p="Send your dates and we will reply on WhatsApp."):
    return ('<section class="band"><div class="wrap reveal"><h2>%s</h2><p>%s</p><div class="row"><button class="btn btn-sun" type="button" data-enquire="1">Enquire now</button><a class="btn btn-ghost" href="%s" target="_blank" rel="noopener">%s Get directions</a></div></div></section>'
            % (h, p, DIRECTIONS, ICON["pin"]))

def chips(l): return '<ul class="chips">%s</ul>' % "".join("<li>%s</li>" % E(x) for x in l)

def rate_rows():
    return "".join('<div class="rate"><div><b>%s</b><small>%s &middot; %s &middot; %s</small></div><span class="p">%s</span></div>' % (E(r["name"]), E(r["size"]), E(r["sleeps"]), E(r["bed"]), E(r["price"])) for r in C["rooms"])

def map_block(h):
    return ('<section><div class="wrap"><div class="sec-head reveal"><p class="eyebrow">Find us</p><h2>%s</h2></div><div class="map reveal"><iframe title="Map of Kuku Royal Lodge" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=%s&amp;output=embed"></iframe></div>'
            '<p class="credit" style="margin-top:10px">Map is based on the address. <a target="_blank" rel="noopener" href="%s">Open in Google Maps</a>.</p></div></section>') % (h, maps_q(), DIRECTIONS)

def words(t):
    out = []
    for n, tok in enumerate(t.split(" ")):
        m = re.match(r"\*(.+?)\*(.*)", tok)
        inner = "<em>%s</em>%s" % (m.group(1), m.group(2)) if m else tok
        out.append('<span class="wd"><span class="w" style="--i:%d">%s</span></span>' % (n, inner))
    return " ".join(out)

# ---------------- pages ----------------
def p_home():
    slides = "".join('<div class="s%s">%s</div>' % (" on" if i == 0 else "", img(k, "auto", eager=(i == 0), sizes="100vw")) for i, k in enumerate(["acacia", "pool2", "room", "garden"]))
    hl = "".join('<p class="hl%s">%s</p>' % (" on" if i == 0 else "", words(t)) for i, t in enumerate(["Comfort, calm and a *royal* welcome.", "Stay in the heart of *Ndola.*", "Rest. Dine. *Unwind.*"]))
    body = ('<section class="hero" aria-label="Welcome"><div class="hero-slides">%s</div><div class="wrap">'
            '<p class="eyebrow">Kansenshi &middot; Ndola &middot; Zambia</p><h1 class="sr-only">Kuku Royal Lodge: comfortable lodge in Kansenshi, Ndola, Zambia</h1>'
            '<div class="hl-box" aria-hidden="true">%s</div><p class="sub-p">Air-conditioned rooms, a restaurant and bar, an outdoor pool and free breakfast, just minutes from Levy Mwanawasa Stadium.</p>'
            '<div class="hero-actions"><a class="btn btn-sun" href="rooms.html">See our rooms</a><a class="btn btn-ghost" href="facilities.html">Facilities</a></div>'
            '%s</div></section>') % (slides, hl, enq_form("hero-bar", hero=True))
    body += '<div class="zig"></div>'
    body += ('<section><div class="wrap split"><div class="media reveal"><div class="collage"><div class="a">%s</div><div class="b">%s</div></div></div>'
             '<div class="reveal" style="--d:1"><p class="eyebrow">Welcome</p><h2>A calm base in Ndola.</h2>'
             '<p class="lead" style="margin-top:16px">Kuku Royal Lodge sits in Kansenshi, beside a shopping centre and close to the stadium, golf course and museum. Come for business, a match or a weekend away and enjoy a comfortable room, a good breakfast and a warm welcome.</p>%s'
             '<div class="stats"><div><b>2</b><span>Room types</span></div><div><b>24h</b><span>Front desk</span></div><div><b>18</b><span>Min to airport</span></div></div>'
             '<p style="margin-top:28px"><a class="btn btn-outline" href="facilities.html">All facilities</a></p></div></div></section>') % (
        img("room", "4/5", sizes="(min-width:900px) 40vw,80vw"), img("garden", "1/1", sizes="30vw"), chips(C["included"]))
    body += ('<section class="bg-sand"><div class="wrap"><div class="sec-head center reveal"><p class="eyebrow">Rooms</p><h2>Two ways to stay.</h2><p>Both rooms are air-conditioned, with a TV, minibar and fridge.</p></div><div class="grid g2">%s</div></div></section>'
             % "".join('<article class="lcard reveal" style="--d:%d">%s<div class="body"><span class="badge">%s</span><h3>%s</h3><p class="area">%s &middot; %s</p><p class="from">%s</p><div class="row"><a class="btn btn-outline btn-sm" href="rooms.html">Details</a><button class="btn btn-primary btn-sm" type="button" data-enquire="1">Enquire</button></div></div></article>'
                       % (i, img(k, "16/10"), E(r["size"]), E(r["name"]), E(r["sleeps"]), E(r["bed"]), E(r["price"])) for i, (r, k) in enumerate(zip(C["rooms"], ["room", "pool1"]))))
    offers = [("bed", "Stay", "Air-conditioned rooms with TV, minibar and free Wi-Fi.", "rooms.html"), ("fork", "Dine", "Free continental breakfast, a restaurant and a bar.", "dining.html"),
              ("glass", "Meet", "Meeting rooms for small gatherings and training.", "events.html"), ("pin", "Explore", "Stadium, golf course and museum close by.", "around-ndola.html")]
    body += ('<section><div class="wrap"><div class="sec-head center reveal"><p class="eyebrow">What we offer</p><h2>Everything for a good stay.</h2></div><div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">%s</div></div></section>'
             % "".join('<a class="fcard reveal" style="--d:%d;text-decoration:none;display:block" href="%s"><div class="ico">%s</div><h3>%s</h3><p>%s</p></a>' % (i, h, ICON[ic], t, d) for i, (ic, t, d, h) in enumerate(offers)))
    body += ('<section class="dark"><div class="wrap split rev"><div class="media reveal">%s</div><div class="reveal" style="--d:1"><p class="eyebrow" style="color:var(--sun)">Dining</p><h2>Start every morning well.</h2>'
             '<p class="lead" style="margin:16px 0 26px">A free continental breakfast is served from 7 to 10 AM, and the restaurant and bar are there for the rest of your day.</p><a class="btn btn-sun" href="dining.html">See dining</a></div></div></section>' % img("food", "4/3", sizes="(min-width:900px) 50vw,100vw"))
    body += ('<section><div class="wrap"><div class="sec-head reveal"><p class="eyebrow">Gallery</p><h2>A glimpse of the journey.</h2></div><div class="tease reveal">%s</div><p class="credit" style="margin-top:12px">Preview images are stock photos, not the lodge itself.</p><p style="margin-top:22px"><a class="btn btn-outline" href="gallery.html">Open gallery</a></p></div></section>'
             % "".join(img(k, "1/1", sizes="(min-width:900px) 25vw,50vw") for k in ["sunrise", "pool1", "events", "garden", "food"]))
    body += cta_band("Book your stay.", "Send your dates and we will take it from there.")
    page("index.html", "Kuku Royal Lodge | Comfortable Lodge in Kansenshi, Ndola, Zambia",
         "Kuku Royal Lodge in Kansenshi, Ndola: air-conditioned rooms, free breakfast, restaurant and bar, outdoor pool and free Wi-Fi and parking.", body, active="index.html", ld=lodging_ld(), welcome=True)

def p_rooms():
    body = phero("Rooms.", "Two air-conditioned room types, with free breakfast included.", "room", "Rooms")
    body += ('<section><div class="wrap split"><div class="reveal"><p class="eyebrow">Choose your room</p><h2>Comfort, plainly done well.</h2><p class="lead" style="margin-top:16px">Pick the Economy Double for a simple, comfortable stay or the Executive Double for extra space and a king or queen bed.</p>'
             '<h4 style="margin:22px 0 10px">In every room</h4>%s<p class="note">%s</p></div><div class="reveal" style="--d:1"><div class="panel-h"><p class="eyebrow">Rooms &amp; rates</p><div class="panel" style="padding:0;border:0">%s</div></div></div></div></section>') % (chips(C["in_room"]), E(C["rates_note"]), rate_rows())
    cards = "".join('<article class="lcard reveal" style="--d:%d">%s<div class="body"><span class="badge">%s</span><h3>%s</h3><p class="area">%s &middot; %s</p><p class="from">%s</p><div class="row"><button class="btn btn-primary btn-sm" type="button" data-enquire="1">Enquire</button></div></div></article>'
                    % (i, img(k, "16/10"), E(r["size"]), E(r["name"]), E(r["sleeps"]), E(r["bed"]), E(r["price"])) for i, (r, k) in enumerate(zip(C["rooms"], ["room", "pool1"])))
    body += '<section class="bg-sand"><div class="wrap"><div class="sec-head reveal"><p class="eyebrow">The rooms</p><h2>Take a closer look.</h2></div><div class="grid g2">%s</div><p class="credit" style="margin-top:14px">Photos are stock images and are not the actual rooms.</p></div></section>' % cards
    body += ('<section><div class="wrap"><div class="sec-head reveal"><p class="eyebrow">Every stay includes</p><h2>The good extras are free.</h2></div>%s<p class="note">Check-in %s. Check-out %s. Pets are not allowed.</p></div></section>') % (chips(C["included"]), C["checkin"].lower(), C["checkout"].lower())
    body += cta_band()
    page("rooms.html", "Rooms & Rates | Kuku Royal Lodge, Ndola", "Economy Double and Executive Double rooms at Kuku Royal Lodge in Kansenshi, Ndola, with air conditioning, TV, minibar and free breakfast.", body)

def p_fac():
    body = phero("Facilities.", "Everything you need, under one roof in Kansenshi.", "pool2", "Facilities")
    body += '<section><div class="wrap"><div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(250px,1fr))">%s</div><p class="note reveal">Facility details come from third-party travel listings and are being confirmed with the lodge.</p></div></section>' % "".join(
        '<div class="fcard reveal" style="--d:%d"><div class="ico">%s</div><h3>%s</h3><p>%s</p></div>' % (i % 3, ICON[ic], E(t), E(d)) for i, (ic, t, d) in enumerate(C["facilities"]))
    body += '<section class="bg-sand"><div class="wrap split"><div class="media reveal">%s</div><div class="reveal" style="--d:1"><p class="eyebrow">Unwind</p><h2>Pool, garden and a barbecue.</h2><p class="lead" style="margin-top:16px">After a long day, cool off in the outdoor pool or settle in the garden by the barbecue grill.</p></div></div></section>' % img("pool1", "4/3", sizes="(min-width:900px) 50vw,100vw")
    body += cta_band()
    page("facilities.html", "Facilities | Kuku Royal Lodge, Ndola", "Restaurant and bar, outdoor pool, garden, free Wi-Fi and parking, 24-hour front desk and meeting rooms at Kuku Royal Lodge, Ndola.", body)

def p_dining():
    body = phero("Dining.", "Free breakfast, a restaurant and a bar.", "garden", "Dining")
    body += ('<section><div class="wrap split"><div class="reveal"><p class="eyebrow">Breakfast</p><h2>A good morning starts here.</h2><p class="lead" style="margin-top:16px">A free continental breakfast is served from 7 to 10 AM. The on-site restaurant and bar are there for lunch, dinner and a drink at the end of the day.</p>'
             '%s<p class="note">Menus and opening times are confirmed by the lodge. Ask when you enquire.</p><p style="margin-top:22px"><button class="btn btn-primary" type="button" data-enquire="1">Ask about dining</button></p></div>'
             '<div class="media reveal" style="--d:1">%s</div></div></section>') % (chips(["Free continental breakfast", "Restaurant", "Bar", "Barbecue grill"]), img("food", "4/3", sizes="(min-width:900px) 50vw,100vw"))
    body += cta_band("Hungry already?", "Message us to ask about the restaurant and bar.")
    page("dining.html", "Dining | Kuku Royal Lodge, Ndola", "Free continental breakfast from 7 to 10 AM, plus a restaurant and bar at Kuku Royal Lodge in Kansenshi, Ndola.", body)

def p_events():
    body = phero("Meetings &amp; events.", "Space for small meetings, training and gatherings.", "conf", "Events")
    body += ('<section><div class="wrap split rev"><div class="media reveal">%s</div><div class="reveal" style="--d:1"><p class="eyebrow">Meeting rooms</p><h2>Meet in comfort.</h2><p class="lead" style="margin-top:16px">Kuku Royal Lodge has meeting rooms, free Wi-Fi and on-site catering, so your team can meet, eat and stay in one place. Tell us your date and group size and we will advise.</p>%s'
             '<p class="note">Capacity and packages are confirmed when you enquire.</p><p style="margin-top:22px"><button class="btn btn-primary" type="button" data-enquire="1">Plan your meeting</button></p></div></div></section>') % (img("conf", "4/3", sizes="(min-width:900px) 50vw,100vw"), chips(["Meeting rooms", "Free Wi-Fi", "Restaurant & bar", "Free parking"]))
    body += '<section class="bg-sand"><div class="wrap split"><div class="reveal"><p class="eyebrow">Match days &amp; groups</p><h2>Close to the stadium.</h2><p class="lead" style="margin-top:16px">Levy Mwanawasa Stadium is about 2 minutes away by car, which makes the lodge a handy base for supporters, teams and event staff.</p></div><div class="media reveal" style="--d:1">%s</div></div></section>' % img("events", "4/3", sizes="(min-width:900px) 50vw,100vw")
    body += cta_band("Planning an event?", "Send us the date and number of guests.")
    page("events.html", "Meetings & Events | Kuku Royal Lodge, Ndola", "Meeting rooms and group stays at Kuku Royal Lodge in Ndola, two minutes from Levy Mwanawasa Stadium.", body)

def p_around():
    body = phero("Around Ndola.", "Stadium, golf, museum and airport, all close by.", "acacia", "Around Ndola")
    body += '<section><div class="wrap"><div class="sec-head reveal"><p class="eyebrow">Nearby</p><h2>Close to what matters.</h2></div><div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(250px,1fr))">%s</div><p class="note reveal">Travel times are approximate and by car.</p></div></section>' % "".join(
        '<a class="scard reveal" style="--d:%d" target="_blank" rel="noopener" href="https://www.google.com/maps/search/?api=1&amp;query=%s"><span class="ico">%s</span><div><b>%s</b><span>%s</span></div></a>' % (i % 3, urllib.parse.quote_plus(n + " Ndola Zambia"), ICON["pin"], E(n), E(t)) for i, (n, t) in enumerate(C["nearby"]))
    body += map_block(E(C["address"]))
    body += cta_band("Staying in Ndola?", "Send your dates and we will reply on WhatsApp.")
    page("around-ndola.html", "Around Ndola | Kuku Royal Lodge", "Kuku Royal Lodge is in Kansenshi, Ndola, close to Levy Mwanawasa Stadium, Ndola Golf Course, Copperbelt Museum and the airport.", body)

def p_gallery():
    order = ["room", "pool1", "garden", "events", "sunrise", "food", "pool2", "conf", "acacia"]
    ars = ["3/4", "4/3", "1/1", "3/4", "4/3", "1/1", "3/4", "4/3", "3/4"]
    tags = ["all"] + sorted({C["images"][k]["tag"] for k in order})
    filt = '<div class="filters" role="group" aria-label="Filter photos">%s</div>' % "".join('<button type="button" data-f="%s" class="%s" aria-pressed="%s">%s</button>' % (t, "on" if t == "all" else "", "true" if t == "all" else "false", "All" if t == "all" else t) for t in tags)
    cells = "".join('<button type="button" data-tag="%s" data-full="%s" data-alt="%s" data-cap="%s">%s</button>' % (C["images"][k]["tag"], u(k, 1800), E(C["images"][k]["alt"]), E(C["images"][k]["alt"] + " | Photo: " + C["images"][k]["by"] + " / Unsplash"), img(k, ars[i], sizes="(min-width:900px) 33vw,50vw")) for i, k in enumerate(order))
    cred = "".join('<li>%s: <a target="_blank" rel="noopener" href="https://unsplash.com/@%s">%s</a> on Unsplash</li>' % (E(C["images"][k]["alt"]), C["images"][k]["h"], E(C["images"][k]["by"])) for k in order)
    body = phero("Gallery.", "A preview of the mood of the lodge.", "sunrise", "Gallery")
    body += '<section><div class="wrap">%s<div class="gal">%s</div><p class="note">These are free-licence stock photos used for this preview. They will be replaced with photos of Kuku Royal Lodge.</p></div></section>' % (filt, cells)
    body += '<section class="bg-sand" id="credits"><div class="wrap"><div class="sec-head"><p class="eyebrow">Credits</p><h2>Photo credits</h2></div><ul class="credit" style="line-height:1.9">%s</ul></div></section>' % cred
    page("gallery.html", "Gallery | Kuku Royal Lodge, Ndola", "Photo gallery for Kuku Royal Lodge in Kansenshi, Ndola.", body)

def p_contact():
    facts = '<li><span class="ico">%s</span><div><h4>Address</h4>%s</div></li>' % (ICON["pin"], E(C["address"]))
    if C["phone"]: facts += '<li><span class="ico">%s</span><div><h4>Phone</h4><a href="tel:%s">%s</a></div></li>' % (ICON["phone"], C["phone"], E(pretty(C["phone"])))
    else: facts += '<li><span class="ico">%s</span><div><h4>Phone &amp; WhatsApp</h4>Contact numbers are being added. Use the enquiry button in the meantime.</div></li>' % ICON["phone"]
    if C["email"]: facts += '<li><span class="ico">%s</span><div><h4>Email</h4><a href="mailto:%s">%s</a></div></li>' % (ICON["mail"], C["email"], C["email"])
    facts += '<li><span class="ico">%s</span><div><h4>Check-in &amp; check-out</h4>Check-in %s. Check-out %s.</div></li>' % (ICON["clock"], C["checkin"].lower(), C["checkout"].lower())
    form = ('<form class="form reveal" id="contactForm" novalidate><h3>Send a message</h3>'
            '<input type="hidden" id="cb" value="kuku">'
            '<div class="field"><label for="cn">Your name</label><input id="cn" type="text" autocomplete="name" required><span class="err" role="alert"></span></div>'
            '<div class="field"><label for="ce">Email</label><input id="ce" type="email" autocomplete="email" required><span class="err" role="alert"></span></div>'
            '<div class="field"><label for="cp">Phone (optional)</label><input id="cp" type="tel" autocomplete="tel"></div>'
            '<div class="field"><label for="cm">Message</label><textarea id="cm" required></textarea><span class="err" role="alert"></span></div>'
            '<input class="hp" type="text" tabindex="-1" autocomplete="off" aria-hidden="true">'
            '<div class="form-status" id="cs" role="status" aria-live="polite"></div>'
            '<div style="display:flex;gap:12px;flex-wrap:wrap"><button class="btn btn-primary" type="submit">Send message</button><button class="btn btn-wa" type="button" id="cwa">%s WhatsApp instead</button></div>'
            '<p class="credit">The lodge will connect this form to its own email and WhatsApp number before the site goes live.</p></form>') % ICON["wa"]
    body = phero("Contact us.", "Find the lodge, or send an enquiry.", "pool2", "Contact")
    body += '<section><div class="wrap split" style="align-items:start"><div class="reveal"><p class="eyebrow">Get in touch</p><h2>We would love to host you.</h2><ul class="facts">%s</ul><p><a class="btn btn-outline" target="_blank" rel="noopener" href="%s">%s Get directions</a></p></div>%s</div></section>' % (facts, DIRECTIONS, ICON["pin"], form)
    body += map_block(E(C["address"]))
    page("contact.html", "Contact | Kuku Royal Lodge, Ndola", "Address, directions and enquiries for Kuku Royal Lodge, Plot 578H Freedomway, Kansenshi, Ndola.", body)

p_home(); p_rooms(); p_fac(); p_dining(); p_events(); p_around(); p_gallery(); p_contact()
pages = ["index", "rooms", "facilities", "dining", "events", "around-ndola", "gallery", "contact"]
dom = "https://%s/" % C["domain"]
open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join("  <url><loc>%s%s.html</loc></url>\n" % (dom, p) for p in pages) + "</urlset>\n")
open(os.path.join(ROOT, "robots.txt"), "w").write("User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n" % dom)
print("built", len(pages), "pages")
