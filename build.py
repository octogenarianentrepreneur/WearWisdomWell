#!/usr/bin/env python3
"""Build wearwisdomwell.com into ./dist. Usage: python3 build.py"""
import html, json, re, shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

from catalog import COLLECTIONS, PRODUCTS, REDIRECTS, WILDCARD_REDIRECTS, ETSY, CC1717_PRICES
from posts import POSTS
import finder

ROOT = Path(__file__).parent
SRC, DIST = ROOT / "src", ROOT / "dist"
SITE = "https://wearwisdomwell.com"
EMAIL = "info@OctogenarianEntrepreneur.com"
SHOP = "https://www.etsy.com/shop/WearWisdomWell"
TODAY = "2026-12-17"
GSV = "jnafY7VISnOXmhaeEXjdmL3bXL-lo9X2uV0H3y7feqE"
META_PIXEL = """<!-- Meta Pixel Code -->
<script>
!function(f,b,e,v,n,t,s)
{if(f.fbq)return;n=f.fbq=function(){n.callMethod?
n.callMethod.apply(n,arguments):n.queue.push(arguments)};
if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
n.queue=[];t=b.createElement(e);t.async=!0;
t.src=v;s=b.getElementsByTagName(e)[0];
s.parentNode.insertBefore(t,s)}(window, document,'script',
'https://connect.facebook.net/en_US/fbevents.js');
fbq('init', '1557942744060731');
fbq('track', 'PageView');
</script>
<noscript><img height="1" width="1" style="display:none"
src="https://www.facebook.com/tr?id=1557942744060731&ev=PageView&noscript=1"
/></noscript>
<!-- End Meta Pixel Code -->"""

E = html.escape
COLL = {c["slug"]: c for c in COLLECTIONS}
PROD = {p["slug"]: p for p in PRODUCTS}
for c in COLLECTIONS:
    c["products"] = [p for p in PRODUCTS if p["collection"] == c["slug"]]

SIZE_CHART = [  # Comfort Colors 1717, inches (from the Printify size chart)
    ("Width", ["18.3", "20.3", "22.0", "24.0", "26.0", "27.8", "29.8"]),
    ("Length", ["26.6", "28.0", "29.4", "30.8", "31.6", "32.5", "33.5"]),
    ("Sleeve", ["16.3", "17.8", "19.0", "20.5", "21.8", "23.3", "24.6"]),
]

# ---------------------------------------------------------------- layout
def page(path, title, desc, body, *, og_image=None, ld=None, og_type="website", crumbs=None):
    canon = SITE + path
    og = SITE + "/img/" + (og_image or "og-default.jpg")
    lds = []
    if crumbs:
        lds.append({"@context": "https://schema.org", "@type": "BreadcrumbList",
                    "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n,
                                         "item": SITE + u} for i, (n, u) in enumerate(crumbs)]})
    lds += ld or []
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    crumb_html = ""
    if crumbs and len(crumbs) > 1:
        parts = [f'<a href="{u}">{E(n)}</a>' for n, u in crumbs[:-1]] + [f"<span>{E(crumbs[-1][0])}</span>"]
        crumb_html = f'<nav class="crumbs" aria-label="Breadcrumb">{" / ".join(parts)}</nav>'
    out = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canon}">
<meta name="google-site-verification" content="{GSV}">
<meta property="og:site_name" content="WearWisdomWell"><meta property="og:type" content="{og_type}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#1C2A39">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,600;1,400&family=Playfair+Display:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-TFHQS1BSD1"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-TFHQS1BSD1');</script>
{META_PIXEL}
{ld_html}
</head><body>
<div class="ship-bar">Free US shipping on orders of $35 or more · 30-day size exchanges</div>
<header class="site"><div class="wrap">
<a class="logo" href="/"><span class="mark">W</span>WearWisdomWell</a>
<nav aria-label="Main"><a href="/shop/">Shop</a><a href="/find-his-shirt/">Find his shirt</a><a href="/blog/">Journal</a><a href="/about/">About</a></nav>
</div></header>
<main class="wrap">{crumb_html}{body}</main>
<footer class="site"><div class="wrap">
<p class="sig">Wit for those wise enough to wear it.</p>
<nav aria-label="Footer"><a href="/shop/">Shop</a><a href="/find-his-shirt/">Find his shirt</a><a href="/blog/">Journal</a><a href="/about/">About</a><a href="/shipping-returns/">Shipping &amp; Returns</a><a href="/contact/">Contact</a><a href="{SHOP}">Our Etsy shop</a></nav>
<p class="small">Family-owned. Shirts printed on demand by Printify; checkout and payment are handled securely by Etsy.</p>
<p class="small">© 2026 WearWisdomWell — <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></footer>
<script>document.addEventListener('click',e=>{{const b=e.target.closest('a[data-etsy]');if(b&&window.gtag){{gtag('event','buy_on_etsy',{{etsy_listing_id:b.dataset.etsy,item_name:b.dataset.name,transport_type:'beacon'}});}}if(b&&window.fbq){{fbq('track','InitiateCheckout');}}}});</script>
<script>document.addEventListener('click',e=>{{const t=e.target.closest('[data-swap]');if(!t)return;e.preventDefault();const m=document.getElementById('main-photo');m.src=t.dataset.swap;m.alt=t.querySelector('img').alt;document.querySelectorAll('[data-swap]').forEach(x=>x.classList.toggle('on',x===t));}});</script>
</body></html>"""
    dest = DIST / path.lstrip("/") / "index.html" if path.endswith("/") else DIST / path.lstrip("/")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out)
    return path

def img(file, alt, w=794, h=794, cls="", lazy=True):
    try:
        w, h = Image.open(SRC / "img" / file).size
    except Exception:
        pass
    return (f'<img src="/img/{file}" alt="{E(alt)}" width="{w}" height="{h}"'
            f'{" loading=\"lazy\"" if lazy else ""} decoding="async"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>')

def price_label(p):
    return f"From ${p['price_from']}"

def card(p, lazy=True):
    return (f'<a class="card" href="/shop/{p["slug"]}/">{img(p["slug"] + "-1.jpg", p["alts"][0], lazy=lazy)}'
            f'<span class="card-body"><span class="card-title">{E(p["short"])}</span>'
            f'<span class="card-blurb">{E(p["blurb"])}</span>'
            f'<span class="card-price">{price_label(p)}</span></span></a>')

def grid(ps, lazy=True):
    return '<div class="grid">' + "".join(card(p, lazy) for p in ps) + "</div>"

def etsy(p):
    return ETSY.format(id=p["etsy_id"])

# ---------------------------------------------------------------- pages
def build_home():
    featured = [PROD[s] for s in ["know-more-than-i-say-tee", "old-and-wise-tee", "liberty-legacy-1776-2026-tee", "never-assume-donkey-tee"]]
    colls = "".join(
        f'<a class="coll" href="/shop/{c["slug"]}/">{img(c["products"][0]["slug"] + "-1.jpg", c["name"] + " collection")}'
        f'<span class="coll-name">{E(c["name"])}</span><span class="coll-short">{E(c["short"])}</span></a>'
        for c in COLLECTIONS)
    posts = "".join(post_teaser(x) for x in POSTS[:3])
    body = f"""
<section class="hero">
<h1>Subtle graphic t-shirts for people who don't need to argue.</h1>
<p class="lede">Understated graphic tees on faith, country and dry wit — set in quiet type on deep, washed cotton. For the one who'd rather be understood than seen.</p>
<p class="order-by" style="background:var(--paper);border:1px solid var(--line);border-left:4px solid var(--navy);border-radius:6px;padding:10px 14px;margin:14px 0"><strong>A good gift doesn't need a holiday.</strong> Birthdays, anniversaries and plain Tuesdays count too. Each shirt is printed to order and ships in 3–5 business days.</p>
<p><a class="btn" href="/shop/">Browse the shirts</a> <a class="btn ghost" href="/find-his-shirt/">Find his shirt in three questions</a></p>
<p class="small"><a href="/blog/gifts-for-grandpa-who-has-everything/">Gifts for the grandpa who has everything</a></p>
</section>
<h2 class="section">Newest designs</h2>
{grid(featured, lazy=False)}
<h2 class="section">Collections</h2>
<div class="colls">{colls}</div>
<section class="promise">
<div><h3>Made when you order</h3><p>Printed on demand, so nothing sits in a warehouse. Ships in 3–5 business days.</p></div>
<div><h3>Checkout on Etsy</h3><p>Every Buy button opens the exact shirt on our Etsy shop, with Etsy Purchase Protection. Rated ★★★★★ 5.0 by our Etsy buyers.</p></div>
<div><h3>Free US shipping at $35</h3><p>That's two shirts — one to keep, one for the friend who shares your outlook.</p></div>
</section>
<h2 class="section">From the journal</h2>
<div class="teasers">{posts}</div>
<section class="about-snip">
<h2>Some things don't need to be shouted.</h2>
<p>WearWisdomWell is a family-owned shop founded by an octogenarian entrepreneur, with decades behind it in farming, finance and real estate. Every design starts with one question: what does this quietly communicate? <a href="/about/">Our story</a>.</p>
</section>"""
    ld = [{"@context": "https://schema.org", "@type": "Organization", "name": "WearWisdomWell",
           "url": SITE + "/", "logo": SITE + "/apple-touch-icon.png", "email": EMAIL, "sameAs": [SHOP]},
          {"@context": "https://schema.org", "@type": "WebSite", "name": "WearWisdomWell", "url": SITE + "/"}]
    page("/", "WearWisdomWell | Subtle Statement Tees for Faith, Country and Dry Wit",
         "Understated graphic tees for people who don't need to argue: quiet patriotism, reflective faith and dry wit, from a family-owned shop.",
         body, ld=ld)

def build_shop():
    sections = "".join(
        f'<h2 class="section"><a href="/shop/{c["slug"]}/">{E(c["name"])}</a></h2><p class="muted">{E(c["short"])}</p>{grid(c["products"], lazy=i > 0)}'
        for i, c in enumerate(COLLECTIONS))
    body = f"""<h1>Shop</h1>
<p class="lede">All {len(PRODUCTS)} designs. Each page shows the price, sizes and colors; the Buy button opens that exact shirt on our Etsy shop for secure checkout.</p>
{sections}"""
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Shop WearWisdomWell",
           "url": SITE + "/shop/", "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": p["name"], "url": f"{SITE}/shop/{p['slug']}/"} for i, p in enumerate(PRODUCTS)]}}]
    page("/shop/", "Shop Subtle Statement Tees | WearWisdomWell",
         "Every WearWisdomWell design: quiet patriotism, understated wit, reflective faith and thoughtful expression. Prices from $22.99.",
         body, ld=ld, crumbs=[("Home", "/"), ("Shop", "/shop/")])

def build_collections():
    for c in COLLECTIONS:
        others = " · ".join(f'<a href="/shop/{o["slug"]}/">{E(o["name"])}</a>' for o in COLLECTIONS if o is not c)
        body = f"""<h1>{E(c["name"])}</h1><p class="lede">{E(c["intro"])}</p>
{grid(c["products"], lazy=False)}
<p class="muted">Other collections: {others}</p>"""
        ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": c["name"], "description": c["intro"],
               "url": f"{SITE}/shop/{c['slug']}/",
               "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": p["name"], "url": f"{SITE}/shop/{p['slug']}/"} for i, p in enumerate(c["products"])]}}]
        page(f"/shop/{c['slug']}/", c.get("title", f"{c['name']} Tees | WearWisdomWell"), c.get("meta", c["intro"][:155]), body,
             og_image=c["products"][0]["slug"] + "-1.jpg", ld=ld,
             crumbs=[("Home", "/"), ("Shop", "/shop/"), (c["name"], f"/shop/{c['slug']}/")])

def size_table():
    head = "".join(f"<th>{s}</th>" for s in ["S", "M", "L", "XL", "2XL", "3XL", "4XL"])
    rows = "".join(f"<tr><th>{n}</th>" + "".join(f"<td>{v}</td>" for v in vals) + "</tr>" for n, vals in SIZE_CHART)
    return (f'<div class="table-scroll"><table class="sizes"><caption>Comfort Colors 1717, inches, laid flat</caption>'
            f'<thead><tr><th></th>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
            '<p class="small">Width is measured armpit to armpit. Measurements can vary by about 1.5 inches. '
            'Relaxed fit; if he\'s between sizes, his usual size is the safe choice.</p>')

def build_products():
    for p in PRODUCTS:
        c = COLL[p["collection"]]
        s = p["slug"]
        thumbs = "".join(
            f'<a href="/img/{s}-{i}.jpg" data-swap="/img/{s}-{i}.jpg" class="thumb{" on" if i == 1 else ""}">'
            + img(f"{s}-{i}.jpg", p["alts"][i - 1], lazy=False) + "</a>"
            for i in (1, 2, 3))
        paras = "".join(f"<p>{E(x)}</p>" for x in p["body"])
        price_line = (f"<strong>From ${p['price_from']}</strong> · {CC1717_PRICES}" if p["cc1717"]
                      else f"<strong>From ${p['price_from']}</strong> · larger sizes cost a little more")
        sizes = (f'<details class="sizechart"><summary>Size chart</summary>{size_table()}</details>' if p["cc1717"]
                 else f'<p class="small">Sizes {p["sizes"]}. The size chart is the last photo on the <a href="{etsy(p)}">Etsy listing</a>.</p>')
        quote = "" if p["body"][0][:18] == p["shirt_text"][:18] else f'<p class="shirt-text">“{E(p["shirt_text"])}”</p>'
        more = [x for x in c["products"] if x is not p][:3] or [x for x in PRODUCTS if x is not p][:3]
        body = f"""<article class="product">
<div class="p-head">
<h1>{E(p["name"]).replace("T-Shirt", "T&#8209;Shirt")}</h1>
{quote}
<p class="price">{price_line}</p>
<a class="btn buy" href="{etsy(p)}" data-etsy="{p['etsy_id']}" data-name="{E(p['short'])}">See sizes &amp; buy on Etsy</a>
<p class="small">Opens this shirt on our Etsy shop. Checkout, payment and Etsy Purchase Protection are handled by Etsy.</p>
<p class="small">★★★★★ <strong>5.0 stars on Etsy</strong> — “Exceeded expectations.” Two shirts reach $35 and ship free in the US.</p>
</div>
<div class="gallery">{img(p["slug"] + "-1.jpg", p["alts"][0], cls="main", lazy=False).replace("<img ", '<img id="main-photo" ', 1)}
<div class="thumbs">{thumbs}</div></div>
<div class="info">
{paras}
<p class="close">{E(p["close"])}</p>
<h2 class="h3">Details</h2>
<ul class="specs">
<li>{E(p["build"])}</li>
<li>Colors: {E(", ".join(p["colors"]))}</li>
<li>Made to order: ships in 3–5 business days, then about a week in transit (US economy)</li>
<li>Free US shipping on orders of $35 or more</li>
<li>Wrong size? <a href="/shipping-returns/">Exchange it within 30 days</a>; damaged or misprinted, we'll make it right</li>
</ul>
{sizes}
<p class="small">Questions before you order? <a href="/contact/">Send a message</a> — we usually reply within a day.</p>
</div></article>
<h2 class="section">More from {E(c["name"])}</h2>
{grid(more)}"""
        offer = {"@type": "Offer", "price": p["price_from"], "priceCurrency": "USD",
                 "availability": "https://schema.org/InStock", "itemCondition": "https://schema.org/NewCondition",
                 "url": etsy(p), "priceValidUntil": "2027-06-30",
                 "seller": {"@type": "Organization", "name": "WearWisdomWell"}}
        ld = [{"@context": "https://schema.org", "@type": "Product", "name": p["name"],
               "description": " ".join(p["body"]), "sku": p["etsy_id"],
               "image": [f"{SITE}/img/{p['slug']}-{i}.jpg" for i in (1, 2, 3)],
               "brand": {"@type": "Brand", "name": "WearWisdomWell"}, "category": "Apparel > T-Shirts",
               "color": ", ".join(p["colors"]), "url": f"{SITE}/shop/{p['slug']}/", "offers": offer}]
        page(f"/shop/{p['slug']}/", f"{p.get('seo_title', p['name'])} | WearWisdomWell",
             f"{p['blurb']} {p['name'].replace(' T-Shirt', ' tee')}, from ${p['price_from']}. Printed to order; checkout on Etsy.",
             body, og_image=p["slug"] + "-1.jpg", ld=ld, og_type="product",
             crumbs=[("Home", "/"), ("Shop", "/shop/"), (c["name"], f"/shop/{c['slug']}/"), (p["short"], f"/shop/{p['slug']}/")])

def expand(body):
    def prod(m):
        p = PROD[m.group(1)]
        return (f'<div class="inline-wrap"><a class="inline-prod" href="/shop/{p["slug"]}/">{img(p["slug"] + "-1.jpg", p["alts"][0])}'
                f'<span><strong>{E(p["name"])}</strong><span class="muted">{price_label(p)} · {E(COLL[p["collection"]]["name"])}</span></span></a>'
                f'<a class="btn buy-inline" href="{etsy(p)}" data-etsy="{p["etsy_id"]}" data-name="{E(p["short"])}">Buy on Etsy</a></div>')
    body = re.sub(r"\{p:([a-z0-9-]+)\}", prod, body)
    body = re.sub(r"\{c:([a-z0-9-]+)\}", lambda m: f'<a href="/shop/{m.group(1)}/">{E(COLL[m.group(1)]["name"])}</a>', body)
    return body

def nice_date(d):
    y, m, dd = d.split("-")
    return f"{['January','February','March','April','May','June','July','August','September','October','November','December'][int(m)-1]} {int(dd)}, {y}"

def post_teaser(x):
    return (f'<a class="teaser" href="/blog/{x["slug"]}/">{img(x["image"], x["title"])}'
            f'<span class="muted small">{nice_date(x["date"])}</span><span class="teaser-title">{E(x["title"])}</span>'
            f'<span class="small">{E(x["desc"])}</span></a>')

def build_blog():
    for x in POSTS:
        words = len(re.sub(r"<[^>]+>", " ", x["body"]).split())
        body = f"""<article class="post">
<p class="muted small">{nice_date(x["date"])}{" · updated " + nice_date(x["modified"]) if x.get("modified") else ""} · {max(1, round(words / 230))} min read</p>
<h1>{E(x["title"])}</h1>
{img(x["image"], x["title"], cls="post-hero", lazy=False)}
{expand(x["body"])}
{FINDER_NOTE if "gift" in x["slug"] else ""}
</article>
<h2 class="section">Keep reading</h2><div class="teasers">{"".join(post_teaser(o) for o in POSTS if o is not x)[:99999]}</div>"""
        ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": x["title"], "description": x["desc"],
               "image": f"{SITE}/img/{x['image']}", "datePublished": x["date"], "dateModified": x.get("modified", x["date"]),
               "author": {"@type": "Organization", "name": "WearWisdomWell"},
               "publisher": {"@type": "Organization", "name": "WearWisdomWell", "logo": {"@type": "ImageObject", "url": SITE + "/apple-touch-icon.png"}},
               "mainEntityOfPage": f"{SITE}/blog/{x['slug']}/", "wordCount": words}]
        page(f"/blog/{x['slug']}/", f"{x['seo_title']} | WearWisdomWell", x["desc"], body,
             og_image=x.get("share_image", x["image"]), ld=ld, og_type="article",
             crumbs=[("Home", "/"), ("Journal", "/blog/"), (x["title"], f"/blog/{x['slug']}/")])
    body = f"""<h1>Journal</h1><p class="lede">Notes on quiet patriotism, reflective faith, dry wit and gifts for people who'd rather be understood than seen.</p>
<div class="teasers">{"".join(post_teaser(x) for x in POSTS)}</div>"""
    ld = [{"@context": "https://schema.org", "@type": "Blog", "name": "WearWisdomWell Journal", "url": SITE + "/blog/",
           "blogPost": [{"@type": "BlogPosting", "headline": x["title"], "url": f"{SITE}/blog/{x['slug']}/", "datePublished": x["date"]} for x in POSTS]}]
    page("/blog/", "Journal | WearWisdomWell", "Notes on quiet patriotism, reflective faith, dry wit and gift ideas from WearWisdomWell.",
         body, ld=ld, crumbs=[("Home", "/"), ("Journal", "/blog/")])

def build_info():
    page("/about/", "About WearWisdomWell | A Family-Owned Shop", "WearWisdomWell is a family-owned shop founded by an octogenarian entrepreneur. Subtle statements for people who don't need to argue.", f"""
<h1>About WearWisdomWell</h1>
<p class="lede">Some things don't need to be shouted.</p>
<p><a class="btn" href="/find-his-shirt/">Find his shirt in three questions</a> <a class="btn ghost" href="/shop/">Browse all the shirts</a></p>
{grid([PROD[s] for s in ["answer-to-one-tee", "old-and-wise-tee", "rosie-the-riveter-flag-tee"]], lazy=False)}
<p>WearWisdomWell makes thoughtful apparel for people who've lived long enough to have formed opinions — and are done explaining them. Our designs speak quietly, for those who prefer conviction over confrontation.</p>
<p>The shop was founded by an octogenarian entrepreneur, out of decades of lived experience in farming, finance, real estate and a great deal of practical problem-solving. It's family-owned and run the way that background would suggest: plainly, carefully, and with an eye on the details.</p>
<h2>What we make</h2>
<p>Graphic tees built around one question: what does this quietly communicate? Our collections cover the things that matter most to people who've earned the right to say so — patriotism without argument, faith without a sermon, humor without meanness, and the kind of wisdom that only comes from having been around long enough to know better.</p>
<h2>How it's made</h2>
<p>Every shirt is printed to order by our production partner, Printify, mostly on Comfort Colors 1717 — a soft, substantial garment-dyed cotton tee in deep, washed colors. We set the type ourselves and keep designs modest in size, so they read as considered rather than loud. Because nothing is printed until you order, there's no warehouse of unsold shirts.</p>
<h2>Why we sell through Etsy</h2>
<p>Etsy handles our checkout, payment and order tracking, and covers eligible orders with Etsy Purchase Protection. You browse here, and each Buy button takes you to that exact shirt on our Etsy shop.</p>
<p>The best statement a shirt can make is one that earns a slow nod from a stranger who gets it.</p>
<p><a class="btn" href="/shop/">Browse the shirts</a></p>
<p class="sig">Wear your convictions — gracefully.</p>""", crumbs=[("Home", "/"), ("About", "/about/")])

    page("/shipping-returns/", "Shipping & Returns | WearWisdomWell", "Shipping times, costs and our make-it-right promise for WearWisdomWell shirts, printed to order and sold on Etsy.", f"""
<h1>Shipping &amp; Returns</h1>
<h2>Shipping</h2>
<ul class="specs">
<li><strong>Made to order.</strong> Each shirt is printed when you order it. Allow 3–5 business days before it ships.</li>
<li><strong>Transit.</strong> US economy shipping usually takes about a week (4–8 business days). Faster standard shipping is offered at checkout.</li>
<li><strong>Cost.</strong> US economy shipping starts at $3.99 for the first shirt, with a smaller charge for each additional shirt. <strong>Orders of $35 or more ship free in the US.</strong></li>
<li><strong>Tracking.</strong> Etsy emails tracking as soon as your order ships. International shipping is available; Etsy shows the cost at checkout.</li>
<li><strong>Gifts.</strong> For a birthday or holiday, ordering about two weeks ahead leaves comfortable room.</li>
</ul>
<h2>Exchanges and our make-it-right promise</h2>
<p><strong>Size exchanges within 30 days.</strong> If the size isn't right, message us through Etsy within 30 days of delivery and we'll exchange it for another size. Because each shirt is printed for you, we offer exchanges rather than refunds for change of mind; the buyer covers return shipping, and the shirt should come back unworn and in its original condition.</p>
<p><strong>Damaged or misprinted?</strong> <a href="/contact/">Message us</a> with a photo and we'll make it right at no cost to you. Eligible orders are also covered by <a href="https://www.etsy.com/purchase-protection">Etsy Purchase Protection</a>.</p>
<h2>Sizing</h2>
<p>Most of our shirts are Comfort Colors 1717, a relaxed fit:</p>
{size_table()}
<p>Not sure? Lay a shirt he already likes flat and measure across the chest, armpit to armpit, then compare.</p>""",
         crumbs=[("Home", "/"), ("Shipping & Returns", "/shipping-returns/")])

    page("/contact/", "Contact | WearWisdomWell", "Questions about a shirt, sizing or an order? Contact WearWisdomWell; we usually reply within a day.", f"""
<h1>Contact</h1>
<p class="lede">Questions before you order? We usually reply within a day.</p>
<ul class="specs">
<li><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><strong>About an order:</strong> message us through <a href="{SHOP}">our Etsy shop</a>, so your order details come with it.</li>
</ul>
<p>We're glad to help with sizing, colors, gift timing, or anything that arrived not quite right.</p>""",
         crumbs=[("Home", "/"), ("Contact", "/contact/")])

    page("/404.html", "Page not found | WearWisdomWell", "That page isn't here.", f"""
<h1>That page isn't here.</h1>
<p class="lede">It may have moved. The shirts are all in one place:</p>
<p><a class="btn" href="/shop/">Browse the shop</a></p>
{grid(PRODUCTS[:4])}""")


FINDER_NOTE = '<p class="finder-note">Still deciding? <a href="/find-his-shirt/">Find his shirt in three questions.</a></p>'

# Same style as the homepage gift note, plus the printable card.
LATE_GIFT_NOTE = ('<p class="order-by" style="background:var(--paper);border:1px solid var(--line);'
                  'border-left:4px solid var(--navy);border-radius:6px;padding:10px 14px;margin:14px 0">'
                  '<strong>Is the day close?</strong> '
                  'Each shirt is printed to order, so allow about two weeks in the US. A late gift still says what it meant to say — '
                  '<a href="/gift-on-its-way/">print a &ldquo;your gift is on its way&rdquo; card</a> '
                  'to put in an envelope or card.</p>')

def build_finder():
    used = {s for h in finder.MATCH.values() for r in h.values() for s in r}
    used |= {v for r in finder.WHO_RULES.values() for v in r.values()}
    cards = {}
    for slug in sorted(used):
        p = PROD[slug]
        cards[slug] = (f'<div class="f-card"><a class="f-photo" href="/shop/{slug}/">{img(slug + "-1.jpg", p["alts"][0])}</a>'
                       f'<div class="f-body"><a class="card-title" href="/shop/{slug}/">{E(p["short"])}</a>'
                       f'<span class="card-blurb">{E(p["blurb"])}</span><span class="card-price">{price_label(p)}</span>'
                       f'<a class="btn buy-inline" href="{etsy(p)}" data-etsy="{p["etsy_id"]}" data-name="{E(p["short"])}">Buy on Etsy</a>'
                       f'<a class="small" href="/shop/{slug}/">Sizes, colors and photos</a></div></div>')
    def group(name, legend, opts):
        btns = "".join(f'<label class="chip"><input type="radio" name="{name}" value="{k}"><span>{E(lab)}</span></label>' for k, lab, *_ in opts)
        return f'<fieldset class="q"><legend>{legend}</legend><div class="chips">{btns}</div></fieldset>'
    data = {"match": finder.MATCH, "rules": finder.WHO_RULES, "cards": cards,
            "heads": {k: h for k, _, h in finder.WHO}}
    body = f"""<article class="finder">
<h1>Find his shirt</h1>
<p class="lede">Three questions. Then three shirts that suit the man you have in mind.</p>
<form id="finder" onsubmit="return false">
{group("who", "1. Who is it for?", finder.WHO)}
{group("holds", "2. What does he hold to?", finder.HOLDS)}
{group("humor", "3. His kind of humor?", finder.HUMOR)}
</form>
<p id="f-hint" class="muted">Answer all three and his shirts appear here.</p>
<section id="f-results" hidden aria-live="polite">
<h2 id="f-head" class="section"></h2>
<div id="f-list" class="f-list"></div>
{LATE_GIFT_NOTE}
<p class="small">Two shirts reach $35 and ship free in the US. Every Buy button opens that exact shirt on our Etsy shop.</p>
<p><a href="/find-his-shirt/" id="f-reset">Start over</a> · <a href="/shop/">See all {len(PRODUCTS)} shirts</a></p>
</section>
</article>
<script>
(function(){{
const D={json.dumps(data, ensure_ascii=False)};
const f=document.getElementById('finder'),res=document.getElementById('f-results'),hint=document.getElementById('f-hint');
let last='';
function pick(who,holds,humor){{
  let out=D.match[holds][humor].slice();const r=D.rules[who]||{{}};
  if(r.include&&!out.includes(r.include))out[2]=r.include;
  if(r.first)out=[r.first].concat(out.filter(s=>s!==r.first)).slice(0,3);
  return out;
}}
function val(n){{const x=f.querySelector('input[name='+n+']:checked');return x?x.value:'';}}
function show(push){{
  const who=val('who'),holds=val('holds'),humor=val('humor');
  const q=new URLSearchParams();if(who)q.set('for',who);if(holds)q.set('holds',holds);if(humor)q.set('humor',humor);
  history.replaceState(null,'',location.pathname+(q.toString()?'#'+q.toString():''));
  if(!(who&&holds&&humor)){{res.hidden=true;hint.hidden=false;return;}}
  const list=pick(who,holds,humor);
  document.getElementById('f-head').textContent=D.heads[who];
  document.getElementById('f-list').innerHTML=list.map(s=>D.cards[s]).join('');
  res.hidden=false;hint.hidden=true;
  const key=who+'|'+holds+'|'+humor;
  if(key!==last){{last=key;if(window.gtag)gtag('event','finder_complete',{{finder_for:who,finder_holds:holds,finder_humor:humor,finder_first:list[0]}});
    if(push)res.scrollIntoView({{behavior:'smooth',block:'start'}});}}
}}
const h=new URLSearchParams(location.hash.slice(1));
[['who','for'],['holds','holds'],['humor','humor']].forEach(([n,k])=>{{const v=h.get(k);const x=v&&f.querySelector('input[name='+n+'][value="'+v.replace(/[^a-z]/g,'')+'"]');if(x)x.checked=true;}});
const L=f.querySelectorAll('legend');
function pron(){{const her=val('who')==='her';L[1].textContent=her?'2. What does she hold to?':'2. What does he hold to?';L[2].textContent=her?'3. Her kind of humor?':'3. His kind of humor?';}}
f.addEventListener('change',()=>{{pron();show(true);}});
document.getElementById('f-reset').addEventListener('click',e=>{{e.preventDefault();f.reset();last='';pron();show(false);window.scrollTo({{top:0,behavior:'smooth'}});}});
window.addEventListener('pageshow',()=>{{pron();show(false);}});
pron();show(false);
}})();
</script>"""
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": "Find his shirt",
           "url": SITE + "/find-his-shirt/",
           "description": "Three questions about the man you're buying for, then three WearWisdomWell shirts that suit him."}]
    page("/find-his-shirt/", "Find His Shirt: A Three-Question Gift Finder | WearWisdomWell",
         "Buying for Dad, Grandpa, a husband or a friend? Answer three quick questions and see the three WearWisdomWell shirts that suit him.",
         body, ld=ld, crumbs=[("Home", "/"), ("Find his shirt", "/find-his-shirt/")])

def build_gift_card():
    body = """
<article class="gift-card-page">
<h1>A gift is on its way</h1>
<p class="lede">Shirt arriving after the day? Print this card, fill in the names by hand, and put it in an envelope or card — a late gift still says what it meant to say.</p>
<p class="no-print"><button class="btn" type="button" onclick="window.print()">Print the card</button></p>
<div class="gift-card">
<p class="gc-brand">WearWisdomWell</p>
<p class="gc-title">A gift is on its way</p>
<p>It isn't here yet — each shirt is made to order, and good things take a little longer.</p>
<p>But one was chosen with you in mind, and it's coming.</p>
<p class="gc-lines">For: <span class="gc-blank">&nbsp;</span><br>From: <span class="gc-blank">&nbsp;</span></p>
<p class="gc-tagline">Wit for those wise enough to wear it.<br>wearwisdomwell.com</p>
</div>
</article>
<style>
.gift-card{max-width:34rem;margin:2rem auto;border:2px solid var(--navy);background:var(--paper);padding:3rem 2.5rem;text-align:center}
.gc-brand{letter-spacing:.18em;text-transform:uppercase;font-size:.8rem;color:var(--gold-ink);margin:0 0 2rem}
.gc-title{font-family:"Playfair Display",Georgia,serif;font-weight:600;color:var(--navy);font-size:2rem;line-height:1.2;margin:0 0 1.25rem}
.gift-card p{font-size:1.1rem;line-height:1.6}
.gc-lines{text-align:left;margin-top:2.5rem;line-height:2.4}
.gc-blank{display:inline-block;border-bottom:1px solid var(--navy);width:65%}
.gc-tagline{margin-top:2.5rem;font-style:italic;color:var(--muted)}
@media print{.ship-bar,header.site,footer.site,.crumbs,.gift-card-page h1,.gift-card-page .lede,.no-print{display:none}body{background:#fff}.gift-card{margin:.5in auto}}
</style>"""
    page("/gift-on-its-way/", "A Gift Is on Its Way: Printable Card | WearWisdomWell",
         "Shirt arriving after the day? Print a \u201cyour gift is on its way\u201d card to put in an envelope or birthday card.",
         body, crumbs=[("Home", "/"), ("Find his shirt", "/find-his-shirt/"), ("Gift card", "/gift-on-its-way/")])

# ---------------------------------------------------------------- assets
def font(size, bold=False):
    for f in ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"]:
        try:
            return ImageFont.truetype(f, size)
        except Exception:
            pass
    return ImageFont.load_default()

NAVY, GOLD, CREAM = (28, 42, 57), (194, 168, 90), (239, 232, 216)

def build_assets():
    (DIST / "img").mkdir(parents=True, exist_ok=True)
    for f in (SRC / "img").glob("*.jpg"):
        shutil.copy(f, DIST / "img" / f.name)
    shutil.copy(SRC / "style.css", DIST / "style.css")
    # Icons and share image are saved in src/static so every build (laptop or Netlify) is byte-identical
    static = SRC / "static"
    if (static / "og-default.jpg").exists():
        for f in ["favicon.svg", "favicon-32.png", "apple-touch-icon.png"]:
            shutil.copy(static / f, DIST / f)
        shutil.copy(static / "og-default.jpg", DIST / "img" / "og-default.jpg")
        return
    # favicon
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#1C2A39"/>'
           '<text x="32" y="45" text-anchor="middle" font-family="Georgia,serif" font-size="38" font-weight="700" fill="#C2A85A">W</text></svg>')
    (DIST / "favicon.svg").write_text(svg)
    for size, name in [(32, "favicon-32.png"), (180, "apple-touch-icon.png")]:
        im = Image.new("RGB", (size, size), NAVY)
        d = ImageDraw.Draw(im)
        fnt = font(int(size * .62), True)
        d.text((size / 2, size / 2), "W", fill=GOLD, font=fnt, anchor="mm")
        im.save(DIST / name)
    # default share image
    im = Image.new("RGB", (1200, 630), NAVY)
    d = ImageDraw.Draw(im)
    d.rectangle([40, 40, 1160, 590], outline=GOLD, width=2)
    d.text((600, 250), "WearWisdomWell", fill=CREAM, font=font(76, True), anchor="mm")
    d.text((600, 345), "Subtle statements for people who don't need to argue.", fill=GOLD, font=font(32), anchor="mm")
    d.text((600, 470), "Wit for those wise enough to wear it.", fill=CREAM, font=font(26), anchor="mm")
    im.save(DIST / "img" / "og-default.jpg", quality=90)

def build_meta(paths):
    urls = "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod></url>" for p in paths if not p.endswith(".html"))
    (DIST / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    lines = [f"{a}  {b}  301" for a, b in REDIRECTS] + [f"{a.rstrip('/')}  {b}  301" for a, b in REDIRECTS]
    lines += [f"{a}  {b}  301" for a, b in WILDCARD_REDIRECTS]
    (DIST / "_redirects").write_text("\n".join(lines) + "\n")
    (DIST / "_headers").write_text("/img/*\n  Cache-Control: public, max-age=2592000\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n")

def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    build_assets()
    build_home(); build_shop(); build_collections(); build_products(); build_blog(); build_info(); build_finder(); build_gift_card()
    paths = (["/", "/shop/"] + [f"/shop/{c['slug']}/" for c in COLLECTIONS] + [f"/shop/{p['slug']}/" for p in PRODUCTS]
             + ["/blog/"] + [f"/blog/{x['slug']}/" for x in POSTS] + ["/find-his-shirt/", "/gift-on-its-way/", "/about/", "/shipping-returns/", "/contact/"])
    build_meta(paths)
    print(f"built {len(paths)} pages into {DIST}")

if __name__ == "__main__":
    main()
