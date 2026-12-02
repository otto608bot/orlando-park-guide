"""Rewrite both packing-list posts into one consistent format. DRAFTS only.

Usage: python3 apply.py [--apply]
"""
from __future__ import annotations

import json, os, re, sys, urllib.request
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = "https://hd7qwtcq.api.sanity.io/v2023-10-01/"
FALLBACK_TAG = "planyourpar0a-20"
DO_NOT_TOUCH = {
    "drafts.disney-vs-universal-with-kids-2026",
    "drafts.blogPost-orlando-theme-parks-for-families",
}

ASINS = {
    "stroller-3dlite": "B00O20OCVC",
    "stroller-fan-amacool": "B085L71L9R",
    "anker-zolo-20k": "B0DT12DNVF",
    "frogg-toggs-chilly-pad": "B08L5LXKGW",
    "cloudten-ponchos-4pk": "B0CP74JJ3Z",
    "hydroflask-32oz": "B0BG6NRL86",
    "thinkbaby-spf50": "B004CDQ73K",
    "hiearcool-pouch-2pk": "B0BTHVCV49",
    "bandaid-proheal": "B077TKLJ8T",
    "autograph-castle": "B0FZYMW236",
    "prohear-032-kids": "B07YRPX74G",
    "bagsmart-cubes-6": "B08Z7SLGMF",
}

# product-id by lowercase title substring (first match wins; order matters — longer first)
PRODUCT_HINTS = [
    ("portable phone charger", "anker-zolo-20k"),
    ("portable power bank", "anker-zolo-20k"),
    ("insulated water bottle", "hydroflask-32oz"),
    ("reusable water bottle", "hydroflask-32oz"),
    ("sunscreen wipes", "thinkbaby-spf50"),
    ("sunscreen lotion", "thinkbaby-spf50"),
    ("sunscreen spf", "thinkbaby-spf50"),
    ("cooling towel", "frogg-toggs-chilly-pad"),
    ("cooling neck gaiter", "frogg-toggs-chilly-pad"),
    ("rain poncho", "cloudten-ponchos-4pk"),
    ("stroller fan", "stroller-fan-amacool"),
    ("clip-on stroller fan", "stroller-fan-amacool"),
    ("blister", "bandaid-proheal"),
    ("moleskin", "bandaid-proheal"),
    ("packing cubes", "bagsmart-cubes-6"),
    ("waterproof phone pouch", "hiearcool-pouch-2pk"),
    ("autograph book", "autograph-castle"),
    ("character autograph", "autograph-castle"),
    ("ear muffs", "prohear-032-kids"),
    ("3dlite", "stroller-3dlite"),
    ("travel stroller", "stroller-3dlite"),
    ("stroller (rent", "stroller-3dlite"),
    ("stroller (reserved", "stroller-3dlite"),
]

# Exact title overrides: old title -> (new title, note or None to auto, product or None/"keep")
# If note is None, one-line the existing note.
OVERRIDES = {
    # 2026 updates (family)
    "The My Disney Experience app is now required for Lightning Lane bookings at all four parks — your phone is your primary access tool, not optional": (
        "My Disney Experience App",
        "Lightning Lane bookings now run through the app at all four parks, so your phone is essential, not optional.",
        None,
    ),
    "Park reservations are no longer required for standard ticket holders, but date-based ticketing remains in effect on peak days — link every family member's ticket to the app before you leave home": (
        "Date-Based Tickets",
        "Park reservations are no longer required for most standard tickets, but you should still link every ticket in the app before you leave home.",
        None,
    ),
    "Lightning Lane works via the app only": (
        "Lightning Lane in the App",
        "If your phone dies, you can't book Lightning Lanes for your kids.",
        None,
    ),
    "Mobile ordering has expanded at quick-service restaurants": (
        "Mobile Food Ordering",
        "A charged phone lets you place and pick up quick-service orders without waiting in a long line.",
        None,
    ),
    "Some thrill rides now require smaller bags for lockers": (
        "Smaller Bags for Lockers",
        "A compact daypack is easier than a large rolling bag when a ride requires a locker.",
        None,
    ),
    "Stroller size limits remain enforced (31\" wide, 52\" long max)": (
        "Stroller Size Limits",
        "Disney still enforces a 31-inch by 52-inch maximum, so measure before you pack.",
        None,
    ),
    # clothing contradiction
    "Rain Jacket (Lightweight, Packable, per person)": (
        "Packable Rain Jacket (Per Person)",
        "Florida storms roll in fast. A compact jacket packs small, breathes, and holds up better than a thin poncho.",
        None,
    ),
    "Rain Ponchos (20-Pack)": (
        "Rain Ponchos (Family Pack)",
        "Keep a compact family pack in the park bag as a backup when a sudden storm hits.",
        "cloudten-ponchos-4pk",
    ),
    "Handheld Fan (USB Rechargeable)": (
        "Handheld Fan (USB Rechargeable)",
        "A USB rechargeable fan is a big help in hot afternoon lines with kids.",
        None,
    ),
    "Portable Phone Charger (20,000mAh+)": (
        "Portable Phone Charger (20,000mAh+)",
        "Lightning Lane, maps, photos, and mobile ordering drain a phone fast. A 20,000mAh bank covers a full park day.",
        "anker-zolo-20k",
    ),
    "Electrolyte Packets": (
        "Electrolyte Packets",
        "Some families add packets to water on hot days. Check labels and ask your pediatrician what's right for your child.",
        None,
    ),
}

# kids packing tip titles that are currently full sentences
KIDS_TIP_OVERRIDES = {
    "Ship your packing cubes to your hotel before you arrive.": (
        "Ship Packing Cubes to Your Hotel",
        "Most retailers will ship to a Disney resort if you address the package to your name, resort, and reservation number.",
        "bagsmart-cubes-6",
    ),
    "Pack cubes by family member, not by trip day.": (
        "Pack Cubes by Family Member",
        "Give every kid a named cube so dirty clothes roll into one bag on the last day.",
        "bagsmart-cubes-6",
    ),
    "Keep one \"park bag\" pre-packed at all times.": (
        "Pre-Pack One Park Bag",
        "Load sunscreen, ponchos, a small first-aid kit, and water bottles before you leave home so the bag is ready each morning.",
        None,
    ),
    "Freeze water bottles for your flight or drive.": (
        "Freeze Water Bottles for Travel",
        "Frozen bottles thaw by arrival and give you cold water in the Orlando heat.",
        "hydroflask-32oz",
    ),
    "Use a lanyard for park tickets and Lightning Lane QR codes.": (
        "Use a Lanyard for Tickets",
        "A lanyard keeps tickets readable and harder for little kids to crumple or lose.",
        None,
    ),
}

FAMILY_HEADINGS = {
    "What to Pack for Disney World With Kids in 2026 — The Complete Family Checklist": None,  # remove heading, keep body
    "2026 Updates: What Changed and How It Affects Your Family Packing List": "What's New in 2026",
    "Electronics and Chargers (Essential for Families in 2026)": "Electronics and Chargers",
    "Sun Protection and Hydration (Florida Heat with Kids Is Different)": "Sun Protection and Hydration",
    "Clothing and Footwear for the Whole Family": "Clothing and Footwear",
    "Health and First Aid for Families": "Health and First Aid",
    "Organization and Packing for Families": "Organization and Packing",
    "Snacks and Food for Kids (Allowed in Parks)": "Snacks and Food",
    "Documents and Money": "Documents and Money",
    "Essentials for Babies and Toddlers": "Essentials for Babies and Toddlers",
    "Essentials for School-Age Kids (Ages 5–10)": "Essentials for School-Age Kids",
    "What NOT to Pack for Disney World With Kids in 2026": "What Not to Pack",
    "2026 Disney World Packing FAQs for Families": "Frequently Asked Questions",
}

KIDS_HEADINGS = {
    "The 25 Disney World Packing List Essentials for Kids (2026)": "The 25 Essentials",
    "Essentials Every Kid Needs at Disney World": "For Every Kid",
    "Packing for Kids Ages 2–4 (Toddlers and Preschoolers)": "Ages 2 to 4",
    "Packing for Kids Ages 5–8 (Early Elementary)": "Ages 5 to 8",
    "Disney World Packing Hacks From Parents Who Learned the Hard Way": "Packing Tips",
    "What NOT to Pack for Disney World": "What Not to Pack",
    "Before You Pack: What You Need to Know About Disney World in 2026": "Before You Pack",
    "Frequently Asked Questions": "Frequently Asked Questions",
}

FAMILY_NUMBERED = {
    "Electronics and Chargers",
    "Sun Protection and Hydration",
    "Clothing and Footwear",
    "Health and First Aid",
    "Organization and Packing",
    "Snacks and Food",
    "Documents and Money",
    "Essentials for Babies and Toddlers",
    "Essentials for School-Age Kids",
}

# Drop these headings and everything until the next H2
DELETE_SECTIONS = {
    "Order Everything on Amazon Before You Leave",
    "Quick Checklist: Disney World Packing for Kids",
    "Plan Your Disney World Trip With Kids",
}

# Paragraphs to drop (exact text start)
DROP_PARAS_STARTS = (
    "This guide covers everything your family needs:",
    "Everything above is available on Amazon",
    "As an Amazon Associate, Plan Your Park earns",
    "---",
)

# Extra one-line notes for kids "before you pack" bullets that are currently uneven
BEFORE_PACK_OVERRIDES = {
    "Kids under 3 enter free": (
        "Kids Under 3 Enter Free",
        "Children ages 2 and under do not need a ticket, but they still need to be with a ticketed adult.",
        None,
    ),
}


def api(path, body=None):
    req = urllib.request.Request(
        P + path,
        data=json.dumps(body).encode() if body else None,
        headers={
            "Authorization": "Bearer " + os.environ["SANITY_API_TOKEN"],
            "Content-Type": "application/json",
        },
    )
    return json.load(urllib.request.urlopen(req))


def get(i):
    d = api("data/doc/production/" + i)["documents"]
    return d[0] if d else None


def text_of(block):
    return "".join(c.get("text") or "" for c in (block.get("children") or []))


def title_note(block):
    title, note, other = "", "", ""
    for c in block.get("children") or []:
        marks = c.get("marks") or []
        t = c.get("text") or ""
        if "description" in marks:
            note += t
        elif "strong" in marks:
            title += t
        else:
            if title:
                note += t
            else:
                other += t
    title = title.strip() or other.strip()
    return title, note.strip()


def new_key(prefix="k"):
    import uuid
    return prefix + uuid.uuid4().hex[:12]


def catalog_url(product_id):
    return f"https://www.amazon.com/dp/{ASINS[product_id]}?tag={FALLBACK_TAG}"


def product_for_title(title):
    low = title.lower()
    # Different items that should not inherit a nearby catalog pick.
    if "gaiter" in low or "wipes" in low:
        return None
    if "power bank" in low and ("small" in low or "pocket" in low or "5,000" in low):
        return None
    for needle, pid in PRODUCT_HINTS:
        if needle in low:
            return pid
    return None


def one_line(note: str) -> str:
    note = (note or "").strip()
    if not note:
        return ""
    parts = re.split(r"(?<=[.!?])\s+", note)
    text = parts[0].strip()
    if len(text) < 55 and len(parts) > 1:
        cand = (text + " " + parts[1]).strip()
        if len(cand) <= 140:
            text = cand
    # Never cut mid-sentence; long first sentences need a manual override.
    if text and text[0].islower():
        text = text[0].upper() + text[1:]
    if text and text[-1] not in ".!?":
        text += "."
    return text


SMALL = {"and", "or", "for", "of", "a", "an", "the", "to", "in", "on", "with", "per", "from", "at", "by"}
KEEP = {"USB", "SPF", "UV", "UPF", "TSA", "ID", "QR", "SPF", "WiFi", "FAQs", "EPCOT"}


def title_case(s: str) -> str:
    # Don't rewrite questions or already mixed special cases aggressively
    if s.endswith("?"):
        return s
    parts = re.split(r"(\([^)]*\)|\s+|/)", s)
    out = []
    word_i = 0
    for part in parts:
        if not part or part.isspace() or part.startswith("(") or part == "/":
            out.append(part)
            continue
        raw = part
        letters = re.sub(r"[^A-Za-z]", "", raw)
        if letters.upper() in KEEP or re.fullmatch(r"\d+.*", raw):
            out.append(raw)
        else:
            low = raw.lower()
            # preserve mid-word caps like Lightning — title case first letter only if not all caps acronym
            if word_i > 0 and low in SMALL:
                out.append(low)
            else:
                out.append(raw[0].upper() + raw[1:] if raw else raw)
            word_i += 1
    return "".join(out).strip()


def set_item(block, title, note, product_id=None, numbered=None):
    children = block.get("children") or []
    tkey = children[0]["_key"] if children else new_key("t")
    nkey = children[1]["_key"] if len(children) > 1 else new_key("n")
    marks_title = ["strong"]
    defs = []
    for d in block.get("markDefs") or []:
        href = d.get("href") or ""
        if "amazon." in href.lower() or "amzn.to" in href.lower():
            continue
        defs.append(d)
    if product_id:
        lkey = new_key("ln")
        marks_title.append(lkey)
        defs.append({"_type": "link", "_key": lkey, "href": catalog_url(product_id)})
    block["children"] = [
        {"_key": tkey, "_type": "span", "marks": marks_title, "text": title},
        {"_key": nkey, "_type": "span", "marks": ["description"], "text": "\n" + note},
    ]
    block["markDefs"] = defs
    block["style"] = "normal"
    if numbered is True:
        block["listItem"] = "number"
        block["level"] = 1
    elif numbered is False:
        block["listItem"] = "bullet"
        block["level"] = 1


def heading_text(block):
    return text_of(block).strip()



# Additional title/note overrides keyed by ORIGINAL title (exact)
EXTRA_OVERRIDES = {
    "Sunscreen SPF 70+": (
        "Sunscreen Lotion (SPF 50+)",
        "Florida sun is intense from spring through early fall. A mineral lotion at SPF 50+ is a solid family default.",
        "thinkbaby-spf50",
    ),
    "Insulated Water Bottle (32oz, leak-proof)": (
        "Insulated Water Bottle (32 oz)",
        "Disney lets you bring reusable bottles, and you can fill them for free at any quick-service restaurant.",
        "hydroflask-32oz",
    ),
    "Comfortable Walking Shoes (already broken in)": (
        "Comfortable Walking Shoes",
        "Your kid will walk several miles a day. Pack shoes that are already broken in, not a brand-new pair.",
        None,
    ),
    "Portable Phone Charger (20,000mAh minimum)": (
        "Portable Phone Charger (20,000mAh+)",
        "Lightning Lane, maps, photos, and mobile ordering drain a phone fast. A 20,000mAh bank covers a full park day.",
        "anker-zolo-20k",
    ),
    "Lightweight Rain Poncho (per person, in your bag not the stroller)": (
        "Rain Poncho (Per Person)",
        "Afternoon storms are common from May through September. Keep a poncho in the bag you carry, not only in the stroller.",
        "cloudten-ponchos-4pk",
    ),
    "Small Backpack or Diaper Bag with Organization Pockets": (
        "Small Backpack or Diaper Bag",
        "You'll carry this for hours. Look for a wet-clothes pocket and a quick-access spot for snacks.",
        None,
    ),
    "Change of Clothes (one full set, left in the stroller or locker)": (
        "Change of Clothes",
        "One water ride, spilled drink, or potty accident is enough. Leave a full set in the stroller or a locker.",
        None,
    ),
    "Mini First-aid Kit (band-aids, children's Tylenol, anti-itch gel)": (
        "Mini First-Aid Kit",
        "Disney has first-aid stations, but walking there takes time. Pack bandages, children's pain reliever, and anti-itch gel.",
        None,
    ),
    "Stroller (rent or bring your own, no larger than 31\" x 52\")": (
        "Stroller (Rent or Bring)",
        "Even if your 4-year-old usually walks, a stroller under the 31-by-52-inch limit is a relief by mid-afternoon.",
        "stroller-3dlite",
    ),
    "Rider Switch Planning for Taller Rides": (
        "Rider Switch Planning",
        "Kids under 40 inches can't ride many headliners, so plan Rider Switch with another adult before you get in line.",
        None,
    ),
    "Motion Sickness Prevention (consult your pediatrician first)": (
        "Motion Sickness Prevention",
        "If your child gets motion sickness, ask your pediatrician about options before the trip, not in the park.",
        None,
    ),
    "Their Own Spending Money in a Lanyard Pouch": (
        "Spending Money in a Lanyard Pouch",
        "A little cash in a lanyard pouch lets kids pick a souvenir without you holding the money all day.",
        None,
    ),
    "A \"plan B\" Conversation Before You Go": (
        "A Plan B Conversation",
        "Talk through a backup plan before you go, so a closed ride or long wait does not catch them off guard.",
        None,
    ),
    "Large strollers (max 31 inches wide, 52 inches long)": (
        "Oversized Strollers",
        "Strollers over 31 by 52 inches will not fit through queues or on buses, so leave the oversized one at home.",
        None,
    ),
    "Expensive Cameras (leave the nice camera at home)": (
        "Expensive Cameras",
        "A smartphone is enough, and you'll spend the day with your kids instead of managing a camera.",
        None,
    ),
    "Pre-portioned daily food portions": (
        "Pre-Portioned Daily Food Portions",
        "You'll over-pack. Every park entrance has a store, and a grocery stop is a short drive from most resorts.",
        None,
    ),
}

# After rewrite, polish by NEW title (and expand short notes).
POLISH_NOTES = {
    "Date-Based Tickets": "Park reservations are no longer required for most standard tickets, but still link every ticket in the app before you leave.",
    "Lightning Lane in the App": "If your phone dies mid-day, you can't book Lightning Lanes, so a charged battery matters as much as the ticket.",
    "Sunscreen Lotion (SPF 50+)": "Pack a lotion-based sunscreen at SPF 50+. Reapply through the day, especially after water rides and afternoon storms.",
    "Sunscreen SPF 50+ Lotion": "Pack a lotion-based sunscreen at SPF 50+. Reapply through the day, especially after water rides and afternoon storms.",
    "Cooling Towel": "Soak it in water and drape it around your neck or your child's when afternoon lines start to feel punishing.",
    "Lip Balm with SPF 30+": "Kids' lips burn in all-day sun and are easy to forget, so toss a stick in the park bag.",
    "Cooling Neck Gaiter": "Wet it, wring it out, and wear it around your neck when a cooling towel is already in use.",
    "Aloe Vera Gel (Travel Size)": "Keep a travel-size tube for the sunburn you didn't quite prevent, especially on shoulders and faces.",
    "Comfortable Walking Shoes": "Athletic shoes or supportive sandals are non-negotiable. Pack a pair that's already broken in.",
    "Comfortable Walking Shoes (per person)": "Athletic shoes or supportive sandals are non-negotiable. Pack a pair that's already broken in.",
    "Extra Pairs of Socks (2–3 per person)": "Kids' feet sweat in the summer heat and get soaked on water rides, so pack two or three extra pairs each.",
    "Lightweight Long-Sleeve Shirt": "For spring and winter visits, a UPF long-sleeve shirt weighs almost nothing and cuts down on sunburn.",
    "Stroller Fan with Clip": "Clip one on in summer. Moving air on a parked stroller makes a hot afternoon much easier on little kids.",
    "Blister Band-Aids / Moleskin": "Kids' feet will hurt after miles of walking. Pack blister bandages before a hot spot turns into a blister.",
    "Wound Care Kit": "Scrapes happen on water rides and playgrounds. Pack bandages, antiseptic wipes, and a small antibiotic ointment.",
    "Wound Care Kit (Band-Aids, Antiseptic Wipes, Neosporin)": "Scrapes happen on water rides and playgrounds. Pack bandages, antiseptic wipes, and a small antibiotic ointment.",
    "Melatonin (10mg)": "If you're coming from another time zone, ask your pediatrician whether a melatonin plan makes sense for bedtime.",
    "Small Backpack or Daypack": "Give the family one dedicated park bag so water, snacks, ponchos, and chargers are not split across pockets.",
    "Laundry Bag or Garment Pouch": "Keeps worn clothes separate from clean ones in the resort room and makes packing up for home faster.",
    "Luggage Scale": "Weigh bags before you leave the resort so you're not paying an overweight fee at the airport.",
    "TSA-Approved Toiletry Bag": "Keeps liquids organized and easy to pull out at airport security.",
    "Reusable Snack Bags": "Pack individual snack portions in reusable bags so you're not opening a dozen wrappers in line.",
    "Granola Bars / Protein Bars": "A compact bar keeps energy up between counter-service meals, especially with hungry kids.",
    "Trail Mix / Nut Packs": "High-calorie, portable, and it doesn't melt in the heat the way chocolate snacks can.",
    "Apples, Bananas, Oranges": "Durable fruit that travels well and gives kids a familiar snack between meals.",
    "Small Soft-Sided Cooler": "Disney allows soft coolers in the parks, which helps if you want to keep drinks or snacks cold.",
    "Hotel Confirmation": "Keep a digital copy in your phone photos so you can pull it up even if email is slow.",
    "Cash (Small Bills)": "Some merchandise carts, pin trading, and tipping are easier with small bills than a card.",
    "Disney Gift Cards": "If you're budgeting a set amount, a Disney gift card is a simple way to cap park spending.",
    "Stroller Blanket": "Park buildings and restaurants are aggressively air-conditioned, and a small blanket helps in the stroller.",
    "Sunscreen Wipes for Kids": "Wipes are easier to apply to squirmy toddlers than lotion, especially for a mid-day reapply.",
    "Diapers and Pull-Ups (as needed)": "Pack enough for full park days plus one backup set, so you're not hunting for a shop mid-afternoon.",
    "Bibs and Burp Cloths": "Quick-service meals get messy with babies and toddlers. A couple of cloths save a mid-day outfit change.",
    "Autograph Book and Pen": "Character meet-and-greets are still a highlight at this age. Bring a pen that writes on a hardcover page.",
    "Disposable Rain Ponchos": "A compact poncho is lighter than a jacket and easy for school-age kids to keep in their own bag.",
    "Charged Tablet or Handheld Game": "For long waits in line, a charged tablet keeps phones free for Lightning Lane and photos.",
    "Reusable Water Bottle with Carrying Strap": "A strap makes it easier for kids to carry their own bottle than a bulky adult flask.",
    "Selfie Sticks, Tripods, and Drones": "These are banned at Disney parks, so leave them at home and use your phone for photos.",
    "Aerosol Spray Sunscreen": "Parks restrict aerosol sprays. Pack a lotion sunscreen instead and leave the spray can at home.",
    "Glass Containers": "Glass is not permitted in the parks, so move snacks and drinks into plastic or reusable bottles.",
    "Outside Alcohol": "Outside alcohol is banned at Disney parks, so leave it at the resort.",
    "Valuable Jewelry": "Disney parks are crowded public spaces. Leave expensive jewelry in the room safe or at home.",
    "Too Many Changes of Clothes": "Pack efficiently. Most resorts have laundry, so you don't need a new outfit for every park day.",
    "Two Snacks per Child per Park Day": "Quick-service meals are pricey and the lines are long, so pack two snacks per child for each park day.",
    "Character Autograph Book or Laminated Card": "Some kids connect with characters through autographs more than rides. A hardcover book and a pen are enough.",
    "Packing Cubes or Compression Sacks": "Cubes keep the suitcase organized by person and make the trip home much easier to pack.",
    "Stroller Fan with Clip (USB rechargeable)": "Florida heat plus a napping toddler in a parked stroller is a rough combination without moving air.",
    "Diaper Genies and Large Diaper Bags": "A regular-size diaper backpack is enough in the parks. Leave the oversized changing setup at home.",
    "Formal Clothing or Nice Shoes": "You will be sweating, and kids will get dirty. Save nice clothes for a meal outside the parks, if at all.",
    "Portable Power Bank (Small, Pocket Size)": "A smaller 5,000–10,000mAh backup fits in a pocket when your main battery bank is in the stroller.",
}

TITLE_RENAMES = {
    "Insulated Water Bottle (32oz, per person)": "Insulated Water Bottle (32 oz)",
    "Sunscreen SPF 50+ Lotion": "Sunscreen Lotion (SPF 50+)",
    "Full-coverage Rain Poncho (not just a hat)": "Full-Coverage Rain Poncho",
    "Stroller Fan with Clip (USB rechargeable)": "Stroller Fan with Clip",
    "USB Charging Cables (2+ per adult)": "USB Charging Cables",
    "Comfortable Walking Shoes (per person)": "Comfortable Walking Shoes",
}

INTROS = {
    "The 25 Essentials": "Start with the items every kid needs, then add the extras for toddlers or early-elementary kids.",
    "Organization and Packing": "A little structure in the suitcase saves time every morning and makes the trip home less chaotic.",
    "Essentials for School-Age Kids": "Once kids are in school, they can carry a few of their own things and care more about autographs, souvenirs, and having a backup plan.",
    "Packing Tips": "These are the habits that make the packing list easier to live with once you're actually on the trip.",
    "What Not to Pack": "Just as important as knowing what to bring is knowing what to leave at home.",
    "Before You Pack": "A few 2026 park rules are worth checking before you start filling the suitcase.",
}

DISCLOSURE = "As an Amazon Associate I earn from qualifying purchases."


def para_block(text):
    return {
        "_type": "block",
        "_key": new_key("p"),
        "style": "normal",
        "markDefs": [],
        "children": [{"_key": new_key("s"), "_type": "span", "marks": [], "text": text}],
    }


def polish(doc):
    body = doc.get("body") or []
    out = []
    for i, block in enumerate(body):
        if block.get("_type") != "block":
            out.append(block)
            continue
        style = block.get("style") or "normal"
        text = text_of(block).strip()
        # Replace the old heads-up disclosure with the exact required sentence.
        if text.startswith("Heads up: some ticket and gear links"):
            out.append(para_block(DISCLOSURE))
            continue
        # Avoid auto-linking "rain poncho" mid-intro.
        if "need a rain poncho or a height check" in text:
            block = deepcopy(block)
            for c in block.get("children") or []:
                if c.get("text") and "rain poncho" in c["text"]:
                    c["text"] = c["text"].replace(
                        "which rides need a rain poncho or a height check",
                        "which rides have a height requirement or a water splash",
                    )
            out.append(block)
            continue
        if style in ("h2", "h3") and text in INTROS:
            # Only insert if the next block is a list or another heading (no intro yet)
            nxt = None
            for j in range(i + 1, len(body)):
                if body[j].get("_type") == "block":
                    nxt = body[j]
                    break
            out.append(block)
            if nxt is not None and (nxt.get("listItem") or (nxt.get("style") in ("h2", "h3"))):
                # Don't duplicate if family What Not already has an intro
                if not (nxt.get("style") == "normal" and not nxt.get("listItem")):
                    out.append(para_block(INTROS[text]))
            continue
        if block.get("listItem"):
            title, note = title_note(block)
            for k, v in TITLE_RENAMES.items():
                if k.casefold() == title.casefold():
                    title = v
                    break
            polish_note = None
            for k, v in POLISH_NOTES.items():
                if k.casefold() == title.casefold():
                    polish_note = v
                    break
            if polish_note or title != title_note(block)[0]:
                pid = None
                hrefs = [d.get("href") for d in (block.get("markDefs") or []) if d.get("href")]
                for h in hrefs:
                    for k, asin in ASINS.items():
                        if asin in (h or ""):
                            pid = k
                            break
                numbered = block.get("listItem") == "number"
                set_item(block, title, polish_note or note, pid, numbered=numbered)
            elif note.endswith(" of.") or note.endswith(" of") or note.endswith(" and.") or len(note) > 140:
                # leftover truncation; one_line the original-looking note if we still have it
                set_item(
                    block,
                    title,
                    one_line(note) if len(one_line(note)) <= 140 else note.split(".")[0] + ".",
                    None if not any("amazon" in (d.get("href") or "") for d in (block.get("markDefs") or [])) else product_for_title(title),
                    numbered=block.get("listItem") == "number",
                )
        out.append(block)
    # Deduplicate intros if polish ran on a heading that already got one from a previous apply
    cleaned = []
    seen_intro_after = None
    for i, block in enumerate(out):
        cleaned.append(block)
    doc["body"] = cleaned
    return doc


def lookup_override(title):
    if not title:
        return None
    tables = (OVERRIDES, KIDS_TIP_OVERRIDES, EXTRA_OVERRIDES, BEFORE_PACK_OVERRIDES)
    for table in tables:
        if title in table:
            return table[title]
        if title.rstrip(".") in table:
            return table[title.rstrip(".")]
    low = title.casefold().rstrip(".")
    for table in tables:
        for k, v in table.items():
            if k.casefold().rstrip(".") == low:
                return v
    return None


def rewrite_doc(doc, kind):
    """kind is 'family' or 'kids'."""
    headings = FAMILY_HEADINGS if kind == "family" else KIDS_HEADINGS
    body = doc.get("body") or []
    new_body = []
    skipping = False
    skip_until = None  # 'h2'
    current_h2 = None
    current_heading = None
    changes = []

    for block in body:
        if block.get("_type") != "block":
            if not skipping:
                new_body.append(block)
            continue
        style = block.get("style") or "normal"
        text = text_of(block).strip()

        if style in ("h2", "h3"):
            if skipping and style == "h2":
                skipping = False
            if not skipping and text in DELETE_SECTIONS:
                skipping = True
                changes.append(("delete-section", text))
                continue
            if skipping:
                continue
            new_h = headings.get(text, text)
            if new_h is None and style == "h2":
                # drop this heading only
                changes.append(("drop-heading", text))
                current_heading = None
                if style == "h2":
                    current_h2 = None
                continue
            if new_h != text:
                # rewrite heading spans, keep marks if any (usually none)
                block = deepcopy(block)
                kids = block.get("children") or []
                if kids:
                    kids[0]["text"] = new_h
                    kids[0]["marks"] = []
                    block["children"] = [kids[0]]
                else:
                    block["children"] = [{"_key": new_key("h"), "_type": "span", "marks": [], "text": new_h}]
                block["markDefs"] = []
                changes.append(("heading", text, new_h))
                text = new_h
            if style == "h2":
                current_h2 = text
            current_heading = text
            new_body.append(block)
            continue

        if skipping:
            continue

        if not block.get("listItem") and style == "normal":
            if any(text.startswith(s) for s in DROP_PARAS_STARTS) or text == "---":
                changes.append(("drop-para", text[:80]))
                continue
            # tighten kids intro under The 25 Essentials: leave as-is
            new_body.append(block)
            continue

        if not block.get("listItem"):
            new_body.append(block)
            continue

        # list item
        block = deepcopy(block)
        old_title, old_note = title_note(block)
        key = old_title
        override = lookup_override(key)
        # before-you-pack: title may be a long sentence starting with a label
        if not override and current_h2 == "Before You Pack":
            for start, trip in BEFORE_PACK_OVERRIDES.items():
                if old_title.startswith(start) or text.startswith(start):
                    override = trip
                    break
            if not override:
                # "Label: rest" pattern
                if ":" in (old_title or text):
                    raw = old_title or text
                    label, rest = raw.split(":", 1)
                    override = (title_case(label.strip()), one_line(rest.strip()), None)

        if override:
            new_title, new_note, product = override
            if not new_note:
                new_note = one_line(old_note) or one_line(old_title)
        else:
            new_title = title_case(old_title) if old_title else title_case(text.split("\n")[0][:80])
            new_note = one_line(old_note) if old_note else one_line(old_title if old_title != new_title else "")
            if not new_note:
                new_note = "Keep this on your list so you are not hunting for it mid-day in the parks."
            product = "auto"

        if product == "auto" or product is None:
            # Don't affiliate leave-home / not-to-pack buy links for items we want unlinked
            pid = product_for_title(new_title) if product == "auto" or product is None else product
        else:
            pid = product

        if current_h2 == "What Not to Pack":
            # no product links on leave-home items, even if the name mentions sunscreen
            pid = None
            if not new_note:
                new_note = one_line(old_note) or "Leave this one at home."

        numbered = current_h2 in FAMILY_NUMBERED or current_h2 == "The 25 Essentials" or current_heading in {
            "For Every Kid", "Ages 2 to 4", "Ages 5 to 8"
        }

        set_item(block, new_title, new_note, pid if pid and pid != "auto" else (product_for_title(new_title) if product == "auto" else pid), numbered=bool(numbered))
        if current_h2 == "What Not to Pack":
            set_item(block, new_title, new_note, None, numbered=False)

        changes.append(("item", old_title[:60], new_title, new_note[:80], "link" if (block.get("markDefs")) else "plain"))
        new_body.append(block)

    doc["body"] = new_body
    polish(doc)
    return changes


def strip_meta(doc):
    return {k: v for k, v in doc.items() if k not in ("_rev", "_createdAt", "_updatedAt")}


def main():
    os.makedirs(HERE / "backup", exist_ok=True)
    targets = [
        {"id": "disney-world-packing-list", "kind": "family", "slug": "disney-world-packing-list"},
        {"id": "disney-world-packing-list-kids", "kind": "kids", "slug": "disney-world-packing-list-kids"},
    ]
    muts, manifest, publish_ids, all_changes = [], [], [], {}
    for t in targets:
        pid = t["id"]
        assert f"drafts.{pid}" not in DO_NOT_TOUCH
        pub = get(pid)
        assert pub, pid
        existing = get("drafts." + pid)
        assert existing is None, "draft already exists: " + pid
        json.dump(pub, open(HERE / "backup" / f"{pid}-published-BEFORE.json", "w"), indent=1, ensure_ascii=False)
        d = strip_meta(pub)
        changes = rewrite_doc(d, t["kind"])
        d["_id"] = "drafts." + pid
        # safety: no old tag, no search urls
        blob = json.dumps(d)
        assert "planyourpark-20" not in blob
        assert "amazon.com/s?" not in blob
        muts.append({"createOrReplace": d})
        publish_ids.append(d["_id"])
        manifest.append({
            "draftId": d["_id"],
            "publishedId": pid,
            "slug": t["slug"],
            "publishedRev": pub["_rev"],
            "changeCount": len(changes),
        })
        all_changes[pid] = changes

    json.dump(manifest, open(HERE / "manifest.json", "w"), indent=1, ensure_ascii=False)
    json.dump(muts, open(HERE / "mutations.json", "w"), indent=1, ensure_ascii=False)
    json.dump({"draftIdsToPublish": publish_ids, "doNotTouch": sorted(DO_NOT_TOUCH)}, open(HERE / "publish-ids.json", "w"), indent=1)
    json.dump(all_changes, open(HERE / "changes.json", "w"), indent=1, ensure_ascii=False)

    # print a readable summary
    for pid, changes in all_changes.items():
        print(f"\n==== {pid} ({len(changes)} edits) ====")
        for c in changes:
            if c[0] in ("heading", "delete-section", "drop-heading", "drop-para"):
                print(" ", c[:3])
        # sample items missing notes?
        items = [c for c in changes if c[0] == "item"]
        print("  items rewritten:", len(items))
        short = [c for c in items if len(c[3]) < 20]
        if short:
            print("  SHORT NOTES:")
            for c in short[:8]:
                print("   ", c)

    if "--apply" in sys.argv:
        r = api("data/mutate/production?returnIds=true", {"mutations": muts})
        json.dump(r, open(HERE / "apply-result.json", "w"), indent=1)
        print("applied", len(r["results"]), "drafts")
        for mid in publish_ids:
            print(" ", mid)
    else:
        print("\ndry run only. Re-run with --apply to write drafts.")


if __name__ == "__main__":
    main()
