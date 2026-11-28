#!/usr/bin/env python3
"""build_pages.py — Vireo (vireo-wells-me), template v2 multi-page static build.

Facts ONLY from card t_5542527b verified-facts + press column (Portland Food Map
2026-10-24) + own FB Page intro + own IG @eatvireo bio, all read 2026-11-27.
No prices, no menu items, no opening date, no naming-origin claim (none sourced).
Shop identity only — zero builder/preview markers (uid 3034). Demo host: every
page carries noindex,nofollow (lane rule; strip only at delivery copy).

Design: evergreen spruce + birch cream + brass; Georgia/Times serif display,
system-ui body; hand-rolled songbird line art; no third-party JS or fonts.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
FACTS = json.load(open(os.path.join(HERE, "site_facts.json")))

ORIGIN = "https://vireo-wells-me-demo.up.railway.app"
BUILT = "2026-11-27"

NAME = "Vireo"
SITE_FULL = "Vireo Restaurant"
STREET = "557 Coles Hill Road"
CITY = "Wells"
REGION = "ME"
ZIP = "04090"
NAP = STREET + ", " + CITY + ", " + REGION + " " + ZIP
PHONE = FACTS["phone"]                      # (207) 251-8059
TEL = "tel:+120****8059"
EMAIL = FACTS["email"]                      # info@vireorestaurant.com
LATLON = (float(FACTS["lat"]), float(FACTS["lon"]))
FB = FACTS["fb"]
IG = FACTS["ig"]
HOURS_TXT = "Tuesday–Saturday, 4:30–9:30 pm"
MAPQ = "https://www.google.com/maps?q=557+Coles+Hill+Road,+Wells,+ME+04090&output=embed"

def canonical(path):
    return ORIGIN + ("/" if path == "/" else path)

# ---------------------------------------------------------------- JSON-LD ----
def restaurant_node():
    return {
        "@type": ["Restaurant", "FoodEstablishment"],
        "@id": canonical("/") + "#restaurant",
        "name": NAME,
        "alternateName": SITE_FULL,
        "url": canonical("/"),
        "telephone": "+1 207 251 8059",
        "email": EMAIL,
        "image": canonical("/og.png"),
        "servesCuisine": "New American",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": STREET,
            "addressLocality": CITY,
            "addressRegion": REGION,
            "postalCode": ZIP,
            "addressCountry": "US",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": LATLON[0], "longitude": LATLON[1]},
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
            "opens": "16:30", "closes": "21:30",
        }],
        "sameAs": [FB, IG],
        "hasMenu": {
            "@type": "Menu", "@id": canonical("/menu") + "#menu",
            "name": "Vireo menu — New American kitchen and cocktail-forward bar",
        },
    }

def website_node():
    return {
        "@type": "WebSite", "@id": canonical("/") + "#site",
        "url": canonical("/"), "name": "Vireo — Wells, Maine", "inLanguage": "en",
        "publisher": {"@id": canonical("/") + "#restaurant"},
    }

def faq_node():
    qa = [
        ("When is Vireo open?",
         "Dinner is served Tuesday through Saturday, 4:30 to 9:30 pm."),
        ("How do you say Vireo?",
         "It is pronounced “veer-ee-o.”"),
        ("What kind of food does Vireo serve?",
         "New American cuisine — internationally inspired dishes and flavors built on traditional American cooking techniques."),
        ("Where is Vireo located?",
         "At " + STREET + " in " + CITY + ", " + REGION + ", in the space once home to Merriland Farm Cafe."),
    ]
    return {
        "@type": "FAQPage", "@id": canonical("/") + "#faq",
        "mainEntity": [{
            "@type": "Question", "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a},
        } for q, a in qa],
    }

def service_node(sid, sname, sdesc):
    return {
        "@type": "Service", "@id": canonical("/") + "#" + sid,
        "name": sname, "description": sdesc,
        "provider": {"@id": canonical("/") + "#restaurant"},
        "areaServed": {"@type": "City", "name": CITY + ", " + REGION},
        "serviceType": sname,
        "availableChannel": {
            "@type": "ServiceChannel",
            "serviceLocation": {"@type": "Place", "name": NAME + " — " + NAP},
        },
    }

def breadcrumb(items):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [{
            "@type": "ListItem", "position": i + 1,
            "name": n, "item": canonical(p),
        } for i, (n, p) in enumerate(items)],
    }

def ld(graph):
    body = {"@context": "https://schema.org", "@graph": graph}
    return "<script type=\"application/ld+json\">" + \
        json.dumps(body, ensure_ascii=False, separators=(", ", ": ")).replace("</", "<\\/") + \
        "</script>"

# ---------------------------------------------------------------- layout ----
def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def head(title, desc, path):
    u = canonical(path)
    return "\n".join([
        "<!DOCTYPE html>",
        "<!-- BUILT-" + BUILT + " -->",
        "<html lang=\"en\">",
        "<head>",
        "<meta charset=\"utf-8\">",
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">",
        "<title>" + esc(title) + "</title>",
        "<meta name=\"description\" content=\"" + esc(desc) + "\">",
        "<meta name=\"robots\" content=\"noindex, nofollow\">",
        "<link rel=\"canonical\" href=\"" + u + "\">",
        "<meta property=\"og:type\" content=\"website\">",
        "<meta property=\"og:site_name\" content=\"" + esc(NAME) + "\">",
        "<meta property=\"og:title\" content=\"" + esc(title) + "\">",
        "<meta property=\"og:description\" content=\"" + esc(desc) + "\">",
        "<meta property=\"og:url\" content=\"" + u + "\">",
        "<meta property=\"og:image\" content=\"" + ORIGIN + "/og.png\">",
        "<meta name=\"twitter:card\" content=\"summary_large_image\">",
        "<meta name=\"twitter:title\" content=\"" + esc(title) + "\">",
        "<meta name=\"twitter:description\" content=\"" + esc(desc) + "\">",
        "<meta name=\"twitter:image\" content=\"" + ORIGIN + "/og.png\">",
        "<link rel=\"icon\" href=\"/favicon.svg\" type=\"image/svg+xml\">",
        "<link rel=\"stylesheet\" href=\"/style.css\">",
    ]) + "\n"

BIRD_MARK = ("<svg class=\"mark\" viewBox=\"0 0 44 30\" width=\"30\" height=\"20\" aria-hidden=\"true\" focusable=\"false\">"
             "<path d=\"M14 21c6-8 12-9 19-4\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\" stroke-linecap=\"round\"/>"
             "<circle cx=\"26\" cy=\"12\" r=\"4.4\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\"/>"
             "<path d=\"M30 11l6 1-6 2\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\" stroke-linejoin=\"round\"/>"
             "<path d=\"M16 22l-9 4m10-3l-8 5\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\" stroke-linecap=\"round\"/>"
             "</svg>")

def header(active):
    nav = [("/", "Home"), ("/menu", "Menu and bar"), ("/new-american-dinner-wells", "Dinner"),
           ("/cocktail-bar-wells", "The bar"), ("/visit", "Visit"), ("/contact", "Contact")]
    links = "".join(
        '<a class="on" href="' + p + '">' + t + "</a>" if p == active else '<a href="' + p + '">' + t + "</a>"
        for p, t in nav)
    return ('<a class="skip" href="#main">Skip to content</a>\n'
            '<header class="site">\n  <a class="brand" href="/">' + BIRD_MARK +
            '<span class="wm">Vireo</span></a>\n  <nav>' + links +
            '</nav>\n  <a class="btn tel" href="' + TEL + '">' + PHONE + "</a>\n</header>\n")

FOOTER = ('<footer class="site">\n'
          '  <div class="foot-cols">\n'
          '    <div class="foot-brand">' + BIRD_MARK.replace('width="30" height="20"', 'width="26" height="18"') +
          ' <span class="foot-wm">Vireo</span>\n'
          '      <p class="pron">pronounced “veer-ee-o”</p>\n'
          '      <p>New American dinner and a cocktail-forward bar in Wells, Maine.</p>\n'
          '    </div>\n'
          '    <div>\n      <p class="foot-h">Find us</p>\n'
          '      <p><a href="/visit">' + STREET + "</a><br>" + CITY + ", " + REGION + " " + ZIP + "</p>\n"
          '      <p><a href="https://www.google.com/maps?q=557+Coles+Hill+Road,+Wells,+ME+04090" rel="noopener">Open in Google Maps</a></p>\n'
          '    </div>\n'
          '    <div>\n      <p class="foot-h">Dinner</p>\n      <p>' + HOURS_TXT + "</p>\n"
          '      <p><a href="' + TEL + '">' + PHONE + '</a><br><a href="mailto:' + EMAIL + '">' + EMAIL + "</a></p>\n"
          '    </div>\n'
          '    <div>\n      <p class="foot-h">Elsewhere</p>\n'
          '      <p><a href="' + FB + '" rel="noopener">Facebook</a><br><a href="' + IG + '" rel="noopener">Instagram</a></p>\n'
          '      <p class="foot-nav"><a href="/menu">Menu and bar</a> · <a href="/visit">Visit</a> · <a href="/contact">Contact</a> · <a href="/privacy">Privacy</a></p>\n'
          '    </div>\n  </div>\n'
          '  <p class="footline">' + SITE_FULL + " · " + NAP + " · " + PHONE + "</p>\n"
          "</footer>\n")

def page(title, desc, path, body, graph):
    return (head(title, desc, path) + ld(graph) + "\n</head>\n<body>\n" +
            header("/" if path == "/" else path) +
            '<main id="main">\n' + body + "\n</main>\n" + FOOTER + "</body>\n</html>\n")

# ---------------------------------------------------------------- art ----
HERO_ART = (
    '<svg class="hero-art" viewBox="0 0 460 320" role="img" aria-label="Line drawing of a small songbird on a leafy branch">'
    '<path class="branch" d="M18 268 C 130 232 290 240 442 196" fill="none"/>'
    '<path class="leaf" d="M96 250 C 104 228 124 220 142 224 C 132 244 112 252 96 250 Z" fill="none"/>'
    '<path class="leaf" d="M330 226 C 340 206 360 198 378 203 C 368 222 348 230 330 226 Z" fill="none"/>'
    '<path class="leaf" d="M398 205 C 405 189 421 182 435 186 C 427 202 411 209 398 205 Z" fill="none"/>'
    '<path class="bird" d="M168 214 C 190 188 226 180 252 194" fill="none"/>'
    '<path class="bird" d="M252 194 C 268 178 288 172 302 176" fill="none"/>'
    '<circle class="bird" cx="312" cy="166" r="17" fill="none"/>'
    '<path class="bird" d="M327 162l26 4-24 9" fill="none"/>'
    '<circle class="dot" cx="317" cy="162" r="2.6"/>'
    '<path class="bird" d="M214 208 C 238 196 262 198 276 212 C 256 222 230 220 214 208 Z" fill="none"/>'
    '<path class="bird" d="M170 213l-40 26m44-18l-36 30" fill="none"/>'
    '<path class="bird" d="M226 224l6 22m16-18l7 21" fill="none"/>'
    '</svg>')

def map_embed(big=True):
    return ('<div class="mapwrap"><div class="mapcell">'
            '<iframe title="Map: Vireo, ' + STREET + ", " + CITY + " " + REGION + '" src="' + MAPQ +
            '" referrerpolicy="no-referrer-when-downgrade" allow="origin; geolocation" '
            'loading="eager"></iframe></div>' +
            ('<div class="mapnote"><p class="foot-h">Come by</p><p>' + NAP + '</p><p>Dinner ' + HOURS_TXT.replace(", ", " ") +
             '</p><p><a class="btn" href="https://www.google.com/maps/dir/?api=1&destination=557+Coles+Hill+Road,+Wells,+ME+04090" rel="noopener">Directions</a></p></div>' if big else "") +
            "</div>")

def cta_band(sub):
    return ('<section class="band"><div class="wrap narrow">'
            '<h2>' + sub + '</h2>\n<div class="cta-row">'
            '<a class="btn big" href="/menu">Menu and bar</a>'
            '<a class="btn ghost big" href="/visit">Hours and directions</a>'
            '<a class="btn brass big" href="' + TEL + '">Call ' + PHONE + "</a>"
            "</div></div></section>\n")

# ---------------------------------------------------------------- copy ----
HOME_TITLE = "Vireo — New American Restaurant and Cocktail Bar, Wells ME"
HOME_DESC = ("New American dinner and a cocktail-forward bar at " + NAP +
             ". Dinner " + HOURS_TXT + ". Chef Daniel Bowden, bar program by Travis Kay.")

HERO = (
    '<section class="hero"><div class="wrap">\n'
    '  <p class="eyebrow">Wells, Maine · pronounced “veer-ee-o”</p>\n'
    '  <h1 class="wordmark">Vireo</h1>\n'
    '  <p class="tagline">Food, drinks, and good times — New American cooking with internationally '
    'inspired flavors built on traditional technique, and a bar program with a real cocktail focus.</p>\n'
    '  <div class="cta-row">\n    <a class="btn big" href="/menu">See the menu and bar</a>\n'
    '    <a class="btn ghost big" href="/visit">Hours and directions</a>\n  </div>\n'
    '  <p class="chip">Dinner ' + HOURS_TXT.replace(", ", " ") + "</p>\n" +
    HERO_ART + "\n</div></section>\n")

HOME_SECTIONS = (
    '<section id="table"><div class="wrap">\n'
    '  <p class="eyebrow">The table</p>\n  <h2>New American, done with intention</h2>\n'
    '  <p>The menu at Vireo is New American cuisine — internationally inspired dishes and flavors '
    'built on traditional American cooking techniques. It comes out of the kitchen of chef '
    '<strong>Daniel Bowden</strong>, who previously ran Pilots Cove Cafe in Sanford.</p>\n'
    '  <p><a href="/new-american-dinner-wells">More about dinner →</a></p>\n</div></section>\n'
    '<section class="dark" id="bar"><div class="wrap">\n'
    '  <p class="eyebrow">The bar</p>\n  <h2>A strong cocktail focus</h2>\n'
    '  <p>The bar program, headed up by general manager <strong>Travis Kay</strong>, leans hard into '
    'cocktails, with a selection of wines and packaged beers alongside.</p>\n'
    '  <p><a href="/cocktail-bar-wells">More about the bar →</a></p>\n</div></section>\n'
    '<section><div class="wrap">\n'
    '  <p class="eyebrow">The people</p>\n  <h2>Two Maineye-tough backgrounds</h2>\n'
    '  <p>Chef Daniel Bowden ran <em>Pilots Cove Cafe</em> in Sanford. Travis Kay has managed '
    '<em>Timber</em> in Bangor, <em>Batson River</em> in Wells and Kennebunk, and <em>Bar\u2019Cino</em> '
    'in Brookline and Watertown. Between them: kitchens, dining rooms, and bars across southern Maine '
    "and greater Boston.</p>\n</div></section>\n"
    '<section class="paper" id="room"><div class="wrap">\n'
    '  <p class="eyebrow">The room</p>\n  <h2>On Coles Hill Road, in a familiar Wells room</h2>\n'
    '  <p>Vireo sits at ' + NAP + ' — the space once home to Merriland Farm Cafe. Dinner is served '
    'Tuesday through Saturday, 4:30 to 9:30 pm.</p>\n</div></section>\n'
    + map_embed() + "\n" +
    '<section class="paper"><div class="wrap"><p class="eyebrow">Good to know</p>\n  <h2>Questions people ask</h2>\n'
    '  <dl class="faq">\n    <dt>How do you say Vireo?</dt><dd>It is pronounced “veer-ee-o.”</dd>\n'
    '    <dt>When are you open?</dt><dd>Dinner, Tuesday through Saturday, 4:30–9:30 pm.</dd>\n'
    '    <dt>What are you serving?</dt><dd>New American cooking — internationally inspired dishes and '
    'flavors on traditional American technique — with a cocktail-forward bar, wines, and packaged beers.</dd>\n'
    '    <dt>Where exactly?</dt><dd>' + NAP + ', in the space once home to Merriland Farm Cafe.</dd>\n  </dl>\n'
    "</div></section>\n")

MENU_TITLE = "Menu and Bar — Vireo, Wells ME"
MENU_DESC = ("What Vireo serves: New American cuisine — internationally inspired dishes on traditional "
             "technique — with a cocktail-forward bar, wines, and packaged beers. Wells, ME.")

MENU_BODY = (
    '<section class="pagehead"><div class="wrap">\n'
    '  <p class="eyebrow">Menu and bar</p>\n  <h1>The cooking and the cocktails</h1>\n'
    '  <p>Vireo is a New American kitchen with a cocktail-forward bar. The menu blends internationally '
    'inspired dishes and flavors with traditional American cooking techniques; the bar, headed by '
    'general manager Travis Kay, keeps a strong cocktail focus with a selection of wines and packaged '
    'beers.</p>\n</div></section>\n'
    '<section><div class="wrap">\n'
    '  <div class="dgrid">\n'
    '    <a class="card" href="/new-american-dinner-wells"><span class="kick">Dinner</span>'
    '<h2>New American dinner in Wells</h2><p>Internationally inspired plates, traditional technique, '
    'served Tuesday through Saturday from 4:30 pm.</p><span class="go">Read more →</span></a>\n'
    '    <a class="card" href="/cocktail-bar-wells"><span class="kick">The bar</span>'
    '<h2>A bar with a real cocktail program</h2><p>Cocktails first, plus wines and packaged beers — '
    'the bar program of GM Travis Kay.</p><span class="go">Read more →</span></a>\n'
    '  </div>\n</div></section>\n'
    '<section class="paper"><div class="wrap narrow">\n'
    '  <h2>Questions about tonight?</h2>\n'
    '  <p>Call <a href="' + TEL + '">' + PHONE + '</a> or use the <a href="/contact">contact form</a> '
    'and the message lands with the restaurant.</p>\n</div></section>\n')

DINNER_TITLE = "New American Dinner — Vireo, Wells ME"
DINNER_DESC = ("New American dinner service in Wells, Maine: internationally inspired dishes and "
               "flavors on traditional American technique, Tuesday–Saturday 4:30–9:30 pm.")

DINNER_BODY = (
    '<section class="pagehead"><div class="wrap">\n'
    '  <p class="eyebrow">Dinner</p>\n  <h1>New American dinner in Wells</h1>\n'
    '  <p>Dinner at Vireo is New American cuisine — internationally inspired dishes and flavors built '
    'on traditional American cooking techniques — served Tuesday through Saturday, 4:30 to 9:30 pm.</p>\n'
    '  <div class="cta-row"><a class="btn" href="/visit">Hours and directions</a>'
    '<a class="btn brass" href="' + TEL + '">Call ' + PHONE + '</a></div>\n'
    '</div></section>\n'
    '<section><div class="wrap">\n'
    '  <p class="eyebrow">The kitchen</p>\n  <h2>Helmed by chef Daniel Bowden</h2>\n'
    '  ' + '<p>The cooking is led by chef Daniel Bowden, who previously ran Pilots Cove Cafe in '
    'Sanford — a kitchen known for cooking straight from the coast with personality.</p>\n'
    '  <p>The menu leans on traditional American technique and reaches outward from there: '
    'internationally inspired dishes and flavors, plated as dinner on Coles Hill Road.</p>\n'
    '</div></section>\n'
    '<section class="paper"><div class="wrap"><p class="eyebrow">More at Vireo</p>\n  <div class="dgrid">\n'
    '    <a class="card" href="/cocktail-bar-wells"><span class="kick">The bar</span>'
    '<h2>Cocktails, wines, packaged beers</h2><p>The bar program leans into cocktails — the natural '
    'partner to dinner.</p><span class="go">Read more →</span></a>\n'
    '    <a class="card" href="/menu"><span class="kick">Menu and bar</span>'
    '<h2>Everything on one page</h2><p>Start here for the full picture of the kitchen and the bar.</p>'
    '<span class="go">Read more →</span></a>\n  </div></div></section>\n' + cta_band("Pull up a chair"))

BAR_TITLE = "Cocktail Bar — Vireo, Wells ME"
BAR_DESC = ("Vireo's bar program in Wells, Maine: a strong cocktail focus with wines and packaged "
            "beers, headed by general manager Travis Kay.")

BAR_BODY = (
    '<section class="pagehead"><div class="wrap">\n'
    '  <p class="eyebrow">The bar</p>\n  <h1>A cocktail bar at the heart of dinner</h1>\n'
    '  <p>The bar program at Vireo is headed up by general manager Travis Kay and built around a '
    'strong cocktail focus, with a selection of wines and packaged beers alongside.</p>\n'
    '  <div class="cta-row"><a class="btn" href="/visit">Hours and directions</a>'
    '<a class="btn brass" href="' + TEL + '">Call ' + PHONE + '</a></div>\n'
    '</div></section>\n'
    '<section><div class="wrap">\n'
    '  <p class="eyebrow">The bar program</p>\n  <h2>Travis Kay runs the bar</h2>\n'
    '  ' + '<p>Kay comes from some of the best rooms in the region: he has managed Timber in Bangor, '
    'Batson River in Wells and Kennebunk, and Bar\u2019Cino in Brookline and Watertown.</p>\n'
    '  <p>At Vireo that means the drink list is not an afterthought — cocktails come first, backed by '
    'wines and packaged beers, poured through dinner, Tuesday through Saturday, 4:30 to 9:30 pm.</p>\n'
    '</div></section>\n'
    '<section class="paper"><div class="wrap"><p class="eyebrow">Pair it with</p>\n  <div class="dgrid">\n'
    '    <a class="card" href="/new-american-dinner-wells"><span class="kick">Dinner</span>'
    '<h2>New American plates</h2><p>The kitchen side of the evening — internationally inspired, '
    'technique-forward.</p><span class="go">Read more →</span></a>\n'
    '    <a class="card" href="/menu"><span class="kick">Menu and bar</span>'
    '<h2>The full picture</h2><p>Kitchen and bar together, on one page.</p>'
    '<span class="go">Read more →</span></a>\n  </div></div></section>\n' + cta_band("Meet at the bar"))

VISIT_TITLE = "Hours and Directions — Vireo, Wells ME"
VISIT_DESC = ("Vireo hours and directions: dinner Tuesday–Saturday 4:30–9:30 pm at " + NAP +
              ". Phone " + PHONE + ".")

VISIT_BODY = (
    '<section class="pagehead"><div class="wrap">\n'
    '  <p class="eyebrow">Visit</p>\n  <h1>Hours and directions</h1>\n'
    '</div></section>\n'
    '<section><div class="wrap">\n'
    '  <div class="vgrid">\n'
    '    <div class="vcard"><p class="foot-h">Dinner hours</p><ul class="hours">\n'
    '      <li><span>Tuesday</span><b>4:30–9:30 pm</b></li>\n'
    '      <li><span>Wednesday</span><b>4:30–9:30 pm</b></li>\n'
    '      <li><span>Thursday</span><b>4:30–9:30 pm</b></li>\n'
    '      <li><span>Friday</span><b>4:30–9:30 pm</b></li>\n'
    '      <li><span>Saturday</span><b>4:30–9:30 pm</b></li>\n'
    '      <li class="off"><span>Sunday and Monday</span><b>no published service</b></li>\n'
    '    </ul><p class="fine">Hours as published by the restaurant. Call ' + PHONE + ' before a trip if your evening depends on it.</p></div>\n'
    '    <div class="vcard"><p class="foot-h">Find the door</p><p>' + STREET + '<br>' + CITY + ", " + REGION + " " + ZIP + '</p>\n'
    '    <p>In the space once home to Merriland Farm Cafe.</p>\n'
    '    <p><a class="btn" href="https://www.google.com/maps/dir/?api=1&destination=557+Coles+Hill+Road,+Wells,+ME+04090" rel="noopener">Get directions</a></p>\n'
    '    <p><a href="' + TEL + '">' + PHONE + '</a><br><a href="mailto:' + EMAIL + '">' + EMAIL + "</a></p></div>\n"
    '  </div>\n</div></section>\n' + map_embed() + cta_band("Evening plans? Call ahead"))

CONTACT_TITLE = "Contact — Vireo, Wells ME"
CONTACT_DESC = ("Contact Vireo: call " + PHONE + ", email " + EMAIL + ", or send a note — " + NAP +
                ". Dinner Tuesday–Saturday 4:30–9:30 pm.")

CONTACT_BODY = (
    '<section class="pagehead"><div class="wrap">\n'
    '  <p class="eyebrow">Contact</p>\n  <h1>Talk to Vireo</h1>\n'
    '  <p>Call, email, or leave a note below — it lands with the restaurant.</p>\n'
    '</div></section>\n'
    '<section><div class="wrap">\n'
    '  <div class="cgrid">\n'
    '    <form class="cform" method="post" action="/contact">\n'
    '      <label>Your name<input name="name" type="text" maxlength="120" required autocomplete="name"></label>\n'
    '      <label>Phone (optional)<input name="phone" type="tel" maxlength="40" autocomplete="tel"></label>\n'
    '      <label>Email<input name="email" type="email" maxlength="160" required autocomplete="email"></label>\n'
    '      <label>Message<textarea name="message" rows="5" maxlength="2000" required></textarea></label>\n'
    '      <button class="btn big" type="submit">Send message</button>\n'
    '    </form>\n'
    '    <aside class="cside">\n'
    '      <p class="foot-h">Direct lines</p>\n'
    '      <p><a class="btn brass big" href="' + TEL + '">' + PHONE + "</a></p>\n"
    '      <p><a href="mailto:' + EMAIL + '">' + EMAIL + "</a></p>\n"
    '      <p class="foot-h">Dinner</p><p>' + HOURS_TXT + "</p>\n"
    '      <p class="foot-h">Address</p><p><a href="/visit">' + STREET + "</a><br>" + CITY + ", " + REGION + " " + ZIP + "</p>\n"
    '    </aside>\n  </div>\n</div></section>\n' + map_embed() + "\n")

PRIVACY_TITLE = "Privacy — Vireo, Wells ME"
PRIVACY_DESC = ("Vireo's website carries no analytics, no cookies of its own, and no tracking scripts; "
                "the contact form sends a message straight to the restaurant.")

PRIVACY_BODY = (
    '<section class="pagehead"><div class="wrap">\n'
    '  <p class="eyebrow">Privacy</p>\n  <h1>Small-site privacy, in plain words</h1>\n'
    '</div></section>\n'
    '<section class="paper"><div class="wrap narrow">\n'
    '  <h2>What this site collects</h2>\n'
    '  <p>This website sets no analytics tools, no cookies of its own, and no third-party tracking '
    'scripts. The only page that sends anything anywhere is the contact form: the name, phone, email, '
    'and message you type are delivered by email to Vireo so the restaurant can answer. Nothing is '
    'sold, shared, or used for advertising.</p>\n'
    '  <h2>The one third-party embed</h2>\n'
    '  <p>The Visit and Contact pages show a Google Maps embed so you can see where ' + STREET + ' is '
    'and tap for directions. When the map loads, Google receives standard request data (including IP '
    'address) under its own privacy policy. No other third-party content loads on this site.</p>\n'
    '  <h2>Server logs</h2>\n'
    '  <p>The hosting server keeps ordinary request logs (address, page, browser string, time) to keep '
    'the site running. That is it.</p>\n'
    '  <h2>Questions</h2>\n'
    '  <p>Email <a href="mailto:' + EMAIL + '">' + EMAIL + "</a> or call " + PHONE + ".</p>\n"
    "</div></section>\n")

THANKS_TITLE = "Thank You — Vireo, Wells ME"
THANKS_DESC = "Your message about Vireo, the New American restaurant in Wells, Maine, is on its way to the team."

THANKS_BODY = (
    '<section class="pagehead"><div class="wrap narrow">\n'
    '  <p class="eyebrow">Thank you</p>\n  <h1>Your note is on its way</h1>\n'
    '  <p>The restaurant has your message and will reply from ' + EMAIL + '. For anything urgent, '
    'call <a href="' + TEL + '">' + PHONE + "</a>.</p>\n"
    '  <div class="cta-row"><a class="btn" href="/menu">Menu and bar</a>'
    '<a class="btn ghost" href="/visit">Hours and directions</a></div>\n'
    '  <p class="chip">Dinner ' + HOURS_TXT.replace(", ", " ") + "</p>\n"
    "</div></section>\n")

NF_TITLE = "Page Not Found — Vireo, Wells ME"
NF_DESC = "That page is not here — find dinner hours, the menu, and directions to Vireo in Wells, Maine."

NF_BODY = (
    '<section class="pagehead"><div class="wrap narrow">\n'
    '  <p class="eyebrow">404</p>\n  <h1>That page is not on this site</h1>\n'
    '  <p>Try the menu and bar, the visit page, or start over from the front.</p>\n'
    '  <div class="cta-row"><a class="btn" href="/menu">Menu and bar</a>'
    '<a class="btn ghost" href="/visit">Visit</a><a class="btn brass" href="/">Home</a></div>\n'
    "</div></section>\n")

# ---------------------------------------------------------------- build ----
PAGES = [
    ("/", HOME_TITLE, HOME_DESC,
     HERO + HOME_SECTIONS + cta_band("Dinner is at 4:30 — see you Tuesday through Saturday"),
     [website_node(), restaurant_node(), faq_node(),
      service_node("dinner-service", "New American dinner service",
                   "New American dinner, Tuesday–Saturday 4:30–9:30 pm at Vireo, " + NAP),
      service_node("bar-service", "Cocktail bar service",
                   "Cocktails with a strong focus, plus wines and packaged beers, at Vireo, " + NAP)]),
    ("/menu", MENU_TITLE, MENU_DESC, MENU_BODY,
     [restaurant_node(),
      {"@type": "Menu", "@id": canonical("/menu") + "#menu", "name": "Vireo menu — New American kitchen and cocktail-forward bar",
       "hasSection": [{"@id": canonical("/") + "#dinner-service"}, {"@id": canonical("/") + "#bar-service"}]}]),
    ("/new-american-dinner-wells", DINNER_TITLE, DINNER_DESC, DINNER_BODY,
     [service_node("dinner-service", "New American dinner service",
                   "New American dinner, Tuesday–Saturday 4:30–9:30 pm at Vireo, " + NAP),
      breadcrumb([("Home", "/"), ("Menu and bar", "/menu"), ("New American dinner", "/new-american-dinner-wells")])]),
    ("/cocktail-bar-wells", BAR_TITLE, BAR_DESC, BAR_BODY,
     [service_node("bar-service", "Cocktail bar service",
                   "Cocktails with a strong focus, plus wines and packaged beers, at Vireo, " + NAP),
      breadcrumb([("Home", "/"), ("Menu and bar", "/menu"), ("The bar", "/cocktail-bar-wells")])]),
    ("/visit", VISIT_TITLE, VISIT_DESC, VISIT_BODY, [restaurant_node(), breadcrumb([("Home", "/"), ("Visit", "/visit")])]),
    ("/contact", CONTACT_TITLE, CONTACT_DESC, CONTACT_BODY, [restaurant_node(), breadcrumb([("Home", "/"), ("Contact", "/contact")])]),
    ("/privacy", PRIVACY_TITLE, PRIVACY_DESC, PRIVACY_BODY, [breadcrumb([("Home", "/"), ("Privacy", "/privacy")])]),
]

UTIL = [
    ("/thanks", THANKS_TITLE, THANKS_DESC, THANKS_BODY),
    ("/nonexistent-xyz-check", NF_TITLE, NF_DESC, NF_BODY),  # server maps 404.html for unknown paths
]

def write(name, content):
    with open(os.path.join(PUB, name), "w", encoding="utf-8") as f:
        f.write(content)

def main():
    os.makedirs(PUB, exist_ok=True)
    for entry in PAGES + UTIL:
        path, title, desc, body = entry[:4]
        graph = entry[4] if len(entry) > 4 else []
        html = page(title, desc, path, body, graph)
        out = "index.html" if path == "/" else path.strip("/") + ".html"
        if path == "/nonexistent-xyz-check":
            out = "404.html"
        write(out, html)
        print("wrote", out, len(html), "bytes")
    write("style.css", CSS)
    print("wrote style.css", len(CSS), "bytes")
    urls = [canonical(p) for p, *_ in PAGES]
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
               "".join("  <url><loc>" + u + "</loc><lastmod>" + BUILT + "</lastmod></url>\n" for u in urls) +
               "</urlset>\n")
    write("sitemap.xml", sitemap)
    robots = ("User-agent: *\nAllow: /\nDisallow: /thanks\nDisallow: /open\nDisallow: /healthz\n\n"
              "Sitemap: " + ORIGIN + "/sitemap.xml\n")
    write("robots.txt", robots)
    print("wrote sitemap.xml (" + str(len(urls)) + " urls) + robots.txt")

# ------------------------------------------------------------------- css ----
CSS = """
/* Vireo — Wells, ME · evergreen + birch cream + brass · hand-rolled, no frameworks, no third-party JS */
:root{
  --spruce:#122619; --pine:#1b3527; --fern:#3f6b4f; --moss:#7fa184; --sage:#b8ccba;
  --cream:#f4efe2; --paper:#faf7ec; --brass:#c2913c; --brasshot:#dcb25e; --ink:#241f16;
  --line:#d9d2bf; --line2:#c7c0ab;
  --serif:Georgia,'Iowan Old Style','Times New Roman',Times,serif;
  --sans:system-ui,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.6 var(--sans)}
h1,h2,h3{font-family:var(--serif);font-weight:600;line-height:1.12;margin:0 0 .55em;letter-spacing:-.01em}
h1{font-size:clamp(2.5rem,5.6vw,4.1rem)}
h2{font-size:clamp(1.6rem,3.2vw,2.3rem)}
p{margin:0 0 1.05em}
a{color:var(--pine)}
a:hover{color:var(--brass)}
.wrap{max-width:1080px;margin:0 auto;padding:0 26px}
.wrap.narrow{max-width:720px}
.skip{position:absolute;left:-9999px}
.skip:focus{left:12px;top:12px;background:var(--brass);color:var(--ink);padding:8px 12px;z-index:9}
strong{color:var(--pine)}
em{font-style:normal;border-bottom:1px dotted var(--line2)}

/* header */
header.site{position:sticky;top:0;z-index:8;display:flex;align-items:center;gap:18px;flex-wrap:wrap;
  padding:12px 26px;background:rgba(250,247,236,.96);border-bottom:1px solid var(--line)}
header.site .brand{display:flex;align-items:center;gap:10px;color:var(--spruce);text-decoration:none;margin-right:auto}
header.site .brand .mark{color:var(--fern)}
.wm{font-family:var(--serif);font-size:1.55rem;font-weight:600;letter-spacing:.01em}
nav{display:flex;flex-wrap:wrap;gap:4px 16px}
nav a{color:var(--ink);text-decoration:none;font-size:.95rem;padding:6px 2px;border-bottom:2px solid transparent}
nav a:hover{color:var(--brass)}
nav a.on{border-bottom-color:var(--brass);color:var(--spruce);font-weight:600}
.btn{display:inline-block;background:var(--spruce);color:var(--cream)!important;border:1px solid var(--spruce);
  border-radius:999px;padding:10px 20px;text-decoration:none;font-weight:600;font-size:.95rem;line-height:1.3}
.btn:hover{background:var(--pine);border-color:var(--pine);color:var(--cream)!important}
.btn.ghost{background:transparent;color:var(--spruce)!important;border-color:var(--line2)}
.btn.ghost:hover{border-color:var(--fern);color:var(--pine)!important}
.btn.brass{background:var(--brass);border-color:var(--brass);color:var(--ink)!important}
.btn.brass:hover{background:var(--brasshot);border-color:var(--brasshot)}
.btn.big{padding:13px 26px;font-size:1.02rem}
.btn.tel{white-space:nowrap}

/* hero */
.hero{background:linear-gradient(160deg,var(--spruce) 0%,var(--pine) 62%,#244432 100%);color:var(--cream);
  padding:72px 26px 84px;position:relative;overflow:hidden}
.hero .wrap{position:relative;z-index:2}
.eyebrow{font-size:.8rem;letter-spacing:.16em;text-transform:uppercase;color:var(--brasshot);font-weight:700;margin-bottom:.8em}
.wordmark{font-size:clamp(4rem,11vw,7.4rem);margin:0 0 .18em;color:var(--cream)}
.tagline{font-family:var(--serif);font-size:clamp(1.15rem,2.3vw,1.5rem);line-height:1.45;color:var(--sage);max-width:610px;margin-bottom:1.4em}
.chip{display:inline-block;border:1px solid rgba(220,178,94,.55);color:var(--brasshot);border-radius:999px;
  padding:7px 16px;font-size:.9rem;font-weight:600}
.cta-row{display:flex;flex-wrap:wrap;gap:12px;margin:0 0 1.2em}
.hero .btn.ghost{color:var(--cream)!important;border-color:rgba(220,227,213,.4)}
.hero .btn.ghost:hover{border-color:var(--brasshot);color:var(--brasshot)!important}
.hero-art{position:absolute;right:2%;top:0;bottom:0;width:min(46%,560px);height:100%;z-index:1;opacity:.85}
.hero-art .branch{stroke:var(--fern);stroke-width:3;stroke-linecap:round}
.hero-art .leaf{stroke:var(--moss);stroke-width:2.4;stroke-linejoin:round}
.hero-art .bird{stroke:var(--brasshot);stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.hero-art .dot{fill:var(--cream)}

/* sections */
section{padding:72px 26px}
section.paper{background:var(--cream)}
section.dark{background:var(--spruce);color:var(--cream)}
section.dark h2{color:var(--cream)}
section.dark p{color:var(--sage)}
section.dark a{color:var(--brasshot)}
section.dark .eyebrow{color:var(--brasshot)}
section.pagehead{background:var(--cream);border-bottom:1px solid var(--line);padding:56px 26px 40px}
section.pagehead p:last-child{margin-bottom:0;max-width:660px}
.kick{display:block;font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;color:var(--brass);font-weight:700;margin-bottom:.5em}
.dgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;margin-top:14px}
.card{display:block;background:#fff;border:1px solid var(--line);border-radius:16px;padding:26px;text-decoration:none;color:var(--ink);transition:border-color .15s}
.card h2{margin-bottom:.4em}
.card p{color:#4c4534;margin-bottom:.5em}
.card .go{color:var(--brass);font-weight:600;font-size:.95rem}
.card:hover{border-color:var(--fern);text-decoration:none}
.faq{margin:14px 0 0;border-top:1px solid var(--line)}
.faq dt{font-family:var(--serif);font-size:1.15rem;font-weight:600;color:var(--spruce);padding:16px 0 4px;border-top:1px solid var(--line)}
.faq dd{margin:0 0 16px;color:#4c4534;border-top:1px solid transparent}
.faq dt:first-of-type{border-top:1px solid var(--line)}
.band{background:var(--pine);color:var(--cream);text-align:center}
.band h2{color:var(--cream)}
.band .cta-row{justify-content:center;margin-bottom:0}

/* visit grid */
.vgrid,.cgrid{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.vcard{background:#fff;border:1px solid var(--line);border-radius:16px;padding:26px}
.hours{list-style:none;margin:0 0 10px;padding:0}
.hours li{display:flex;justify-content:space-between;gap:12px;padding:8px 0;border-bottom:1px dashed var(--line)}
.hours .off span,.hours .off b{color:#7c745f;font-weight:400}
.hours b{font-family:var(--serif)}
.fine{font-size:.85rem;color:#6b6350;margin:8px 0 0}
.foot-h{font-size:.8rem;letter-spacing:.14em;text-transform:uppercase;color:var(--brass);font-weight:700;margin-bottom:.5em}

/* maps */
.mapwrap{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:18px;padding:0 26px;background:var(--cream)}
.mapwrap .mapcell{grid-column:1/2}
.mapcell{border:1px solid var(--line);border-radius:16px;overflow:hidden;min-height:380px;background:#fff}
.mapcell iframe{display:block;width:100%;height:100%;min-height:380px;border:0}
.mapnote{padding:26px 10px;background:var(--cream)}
.mapnote p:last-child{margin-top:14px}
section + .mapwrap,.mapwrap + section{padding-top:64px;padding-bottom:64px}

/* form */
.cform{background:#fff;border:1px solid var(--line);border-radius:16px;padding:26px;display:grid;gap:14px}
.cform label{display:grid;gap:6px;font-weight:600;font-size:.95rem;color:var(--spruce)}
.cform input,.cform textarea{font:inherit;font-size:1rem;padding:11px 13px;border:1px solid var(--line2);border-radius:10px;background:var(--paper);color:var(--ink)}
.cform input:focus,.cform textarea:focus{outline:2px solid var(--fern);border-color:var(--fern)}
.cside{padding:6px 10px}
.cside p:last-child{margin-bottom:0}

/* footer */
footer.site{background:var(--spruce);color:var(--sage);padding:64px 26px 34px}
.foot-cols{display:grid;grid-template-columns:1.3fr 1fr 1fr 1fr;gap:26px;max-width:1080px;margin:0 auto}
.foot-brand svg{color:var(--moss)}
.foot-wm{font-family:var(--serif);font-size:1.4rem;color:var(--cream);vertical-align:middle}
.pron{color:var(--brasshot);font-size:.85rem;margin:.4em 0 .8em}
footer.site p{margin:0 0 .8em}
footer.site a{color:var(--sage);text-decoration:underline;text-underline-offset:3px}
footer.site a:hover{color:var(--brasshot)}
.foot-h{color:var(--brasshot)}
.foot-nav{font-size:.9rem}
.footline{max-width:1080px;margin:34px auto 0;padding-top:20px;border-top:1px solid rgba(184,204,186,.25);font-size:.88rem;color:#93a795}

/* misc */
section .dgrid + p,section .vgrid + p{margin-top:18px}
.hero .chip{margin-top:8px}
@media (max-width:1024px){
  .hero-art{width:min(38%,420px);opacity:.6}
  .mapwrap{grid-template-columns:1fr}
  .mapwrap .mapcell{grid-column:auto}
  .mapnote{padding:0 0 26px}
  section + .mapwrap,.mapwrap + section{padding-top:48px;padding-bottom:48px}
}
@media (max-width:720px){
  body{font-size:16px}
  header.site{padding:10px 18px}
  nav{order:3;width:100%;gap:2px 12px}
  .btn.tel{order:2}
  .brand{margin-right:auto}
  section,.hero{padding-left:18px;padding-right:18px}
  .mapwrap{padding:0 18px}
  .dgrid,.vgrid,.cgrid{grid-template-columns:1fr}
  .foot-cols{grid-template-columns:1fr 1fr}
  .hero{padding:52px 18px 64px}
  .hero-art{display:none}
  section{padding-top:52px;padding-bottom:52px}
  .mapnote{padding:26px 0 10px}
}
@media (max-width:480px){
  .foot-cols{grid-template-columns:1fr}
  .cta-row .btn{width:100%;text-align:center}
}
"""

if __name__ == "__main__":
    main()
