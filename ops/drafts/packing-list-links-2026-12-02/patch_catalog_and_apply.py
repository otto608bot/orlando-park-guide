"""Add new catalog ASINs and link buyable packing-list draft items. DRAFTS only."""
from __future__ import annotations

import json, os, re, sys, uuid, urllib.request
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
CATALOG = REPO / "web/src/config/amazon-products.ts"
P = "https://hd7qwtcq.api.sanity.io/v2023-10-01/"
FALLBACK = "planyourpar0a-20"
DO_NOT_TOUCH = {
    "drafts.disney-vs-universal-with-kids-2026",
    "drafts.blogPost-orlando-theme-parks-for-families",
}

DATA = json.loads((HERE / "new-products.json").read_text())
PRODUCTS = DATA["products"]
TITLE_MAP = {k.casefold(): v for k, v in DATA["titleMap"].items()}
UNLINKED_REASONS = {k.casefold(): v for k, v in DATA["unlinkedReasons"].items()}
LEAVE_HOME = set(DATA["leaveHomeSections"])
RETITLES = {k.casefold(): v for k, v in DATA.get("retitles", {}).items()}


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


def new_key(prefix="k"):
    return prefix + uuid.uuid4().hex[:12]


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
    return (title.strip() or other.strip()), note.strip()


def catalog_url(pid):
    asin = PRODUCTS[pid]["asin"] if pid in PRODUCTS else None
    if not asin:
        # existing catalog asin lookup via id string only for known new/old map
        existing = {
            "anker-zolo-20k": "B0DT12DNVF",
            "hydroflask-32oz": "B0BG6NRL86",
            "thinkbaby-spf50": "B004CDQ73K",
            "frogg-toggs-chilly-pad": "B08L5LXKGW",
            "cloudten-ponchos-4pk": "B0CP74JJ3Z",
            "stroller-fan-amacool": "B085L71L9R",
            "bandaid-proheal": "B077TKLJ8T",
            "bagsmart-cubes-6": "B08Z7SLGMF",
            "hiearcool-pouch-2pk": "B0BTHVCV49",
            "autograph-castle": "B0FZYMW236",
            "stroller-3dlite": "B00O20OCVC",
            "prohear-032-kids": "B07YRPX74G",
        }
        asin = existing[pid]
    return f"https://www.amazon.com/dp/{asin}?tag={FALLBACK}"


def set_item(block, title, note, product_id=None):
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


def patch_catalog():
    text = CATALOG.read_text()
    # extend type union
    to_add = [pid for pid in PRODUCTS if f'| "{pid}"' not in text]
    if to_add:
        # Insert new union members just before the closing semicolon of AmazonProductId
        i = text.find("export type AmazonProductId")
        j = text.find(";", i)
        if i < 0 or j < 0:
            raise SystemExit("type union not found")
        addition = "\n" + "\n".join(f'  | "{pid}"' for pid in to_add)
        text = text[:j] + addition + text[j:]

    # insert product objects before closing of AMAZON_PRODUCTS
    close = text.find("export const FAMILY_PACK_IDS")
    if close < 0:
        raise SystemExit("FAMILY_PACK_IDS not found")
    # find the closing }; of AMAZON_PRODUCTS just before FAMILY_PACK_IDS
    brace = text.rfind("};", 0, close)
    if brace < 0:
        raise SystemExit("AMAZON_PRODUCTS end not found")
    chunks = []
    for pid, p in PRODUCTS.items():
        if f'id: "{pid}"' in text:
            continue
        name = p["name"].replace('"', '\\"')
        why = p["why"].replace('"', '\\"')
        chunks.append(
            f'  "{pid}": {{\n'
            f'    id: "{pid}",\n'
            f'    name: "{name}",\n'
            f'    why: "{why}",\n'
            f'    asin: "{p["asin"]}",\n'
            f"  }},"
        )
    if chunks:
        text = text[:brace] + "\n".join(chunks) + "\n" + text[brace:]

    CATALOG.write_text(text)
    print("catalog patched", CATALOG)


def rewrite_doc(doc):
    report = {"linked": [], "unlinked": []}
    h2 = ""
    for block in doc.get("body") or []:
        if block.get("_type") != "block":
            continue
        style = block.get("style") or "normal"
        if style in ("h2", "h3"):
            if style == "h2":
                h2 = text_of(block).strip()
            continue
        if not block.get("listItem"):
            continue
        block_copy = block  # mutate in place
        title, note = title_note(block)
        key = title.casefold()
        pid = None
        if h2 not in LEAVE_HOME:
            pid = TITLE_MAP.get(key)
        if pid:
            out_title = RETITLES.get(key, title)
            set_item(block, out_title, note or "Keep this on your list for a smoother park day.", pid)
            report["linked"].append({"section": h2, "title": title, "product": pid})
        else:
            # ensure leftover amazon links on leave-home / non-buyable are removed
            set_item(block, title, note, None)
            reason = UNLINKED_REASONS.get(key)
            if h2 in LEAVE_HOME:
                reason = reason or "Leave-home item; not a product we recommend buying."
            report["unlinked"].append({"section": h2, "title": title, "reason": reason or "No catalog pick assigned."})
    return report


def main():
    patch_catalog()
    targets = [
        "disney-world-packing-list",
        "disney-world-packing-list-kids",
    ]
    os.makedirs(HERE / "backup", exist_ok=True)
    muts, reports = [], {}
    for pid in targets:
        assert f"drafts.{pid}" not in DO_NOT_TOUCH
        draft = get("drafts." + pid)
        pub = get(pid)
        assert draft, "missing draft " + pid
        json.dump(draft, open(HERE / "backup" / f"{pid}-draft-BEFORE.json", "w"), indent=1, ensure_ascii=False)
        d = {k: v for k, v in deepcopy(draft).items() if k not in ("_rev", "_createdAt", "_updatedAt")}
        d["_id"] = "drafts." + pid
        reports[pid] = rewrite_doc(d)
        blob = json.dumps(d)
        assert "planyourpark-20" not in blob
        assert "amazon.com/s?" not in blob
        muts.append({"createOrReplace": d})

    json.dump(reports, open(HERE / "link-report.json", "w"), indent=2, ensure_ascii=False)
    json.dump(muts, open(HERE / "mutations.json", "w"), indent=1, ensure_ascii=False)

    for pid, rep in reports.items():
        print(f"\n==== {pid} linked={len(rep['linked'])} unlinked={len(rep['unlinked'])} ====")
        print("  LINKED:")
        for item in rep["linked"]:
            print(f"    {item['section']}: {item['title']} -> {item['product']}")
        print("  UNLINKED:")
        for item in rep["unlinked"]:
            print(f"    {item['section']}: {item['title']} — {item['reason']}")

    if "--apply" in sys.argv:
        r = api("data/mutate/production?returnIds=true", {"mutations": muts})
        json.dump(r, open(HERE / "apply-result.json", "w"), indent=1)
        print("applied", len(r["results"]), "drafts")
    else:
        print("\ndry run only. Re-run with --apply to write drafts.")


if __name__ == "__main__":
    main()
