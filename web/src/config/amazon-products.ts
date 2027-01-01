/**
 * Plan Your Park Amazon product catalog.
 *
 * Single source for packing-list pick modules, post gear boxes, and /deals/
 * cards. Monthly link checks should walk AMAZON_PRODUCTS and hit each
 * https://www.amazon.com/dp/{asin} URL.
 *
 * Verified on November 24, 2026. January 1, 2027 monthly check replaced dead, unavailable, and weak picks. Do not put prices or live star ratings
 * on the site. Page-type tracking IDs (pyp-pack-20 and the rest) were
 * created the same day; planyourpar0a-20 stays the fallback for the
 * footer, the disclosure page, and hrefs stored in Sanity.
 *
 * Swaps vs the November 23 plan:
 * - Kept AMACOOL B085L71L9R. Newer metal-clip fans (JISULIFE) were either
 *   4.0/142 or had too few reviews to replace a long-running pick.
 * - Kept 3Dlite B00O20OCVC (in stock, 6 left). The newer Jet Black
 *   listing (B07N16CCQC) was quoting a 1–2 month ship time.
 * - Replaced Band-Aid Hydro Seal pack-of-3 B0D14VV1JL (unavailable) with
 *   Band-Aid Pro Heal hydrocolloid blister bandages B077TKLJ8T (in stock).
 * - Included PROHEAR 032 kids muffs B07YRPX74G on the kids list only
 *   after confirming the page was in stock.
 * - Added BAGSMART compression packing cubes, 6-set B08Z7SLGMF (in
 *   stock, 4 left, 4.6 / 13,645) for leftover in-body links. Not added
 *   to the approved pick-list modules.
 */

export const AMAZON_ASSOCIATE_TAG = "planyourpar0a-20";

/** Exact Amazon Associates disclosure sentence. Show this near every module. */
export const AMAZON_DISCLOSURE =
  "As an Amazon Associate I earn from qualifying purchases.";

export const AMAZON_LINK_REL = "sponsored noopener noreferrer" as const;

export type AmazonProductId =
  | "stroller-3dlite"
  | "stroller-fan-amacool"
  | "anker-zolo-20k"
  | "frogg-toggs-chilly-pad"
  | "cloudten-ponchos-4pk"
  | "hydroflask-32oz"
  | "thinkbaby-spf50"
  | "hiearcool-pouch-2pk"
  | "bandaid-proheal"
  | "autograph-castle"
  | "prohear-032-kids"
  | "bagsmart-cubes-6"
  | "anker-cables-2pk"
  | "ugreen-car-charger"
  | "anker-323-wall"
  | "anker-nano-5k"
  | "fire-kids-tablet-8"
  | "soundcore-q20i"
  | "jisulife-handheld-fan"
  | "sunday-adventure-hat"
  | "sunbum-lip-spf30"
  | "pedialyte-packets"
  | "tylenol-kids-chewables"
  | "zyrtec-kids-syrup"
  | "seaband-kids"
  | "purell-travel"
  | "jj-travel-firstaid"
  | "aquaphor-baby-travel"
  | "osprey-daylite-cinch"
  | "ziploc-gallon"
  | "travel-inspira-scale"
  | "nature-valley-variety"
  | "kind-minis"
  | "simple-modern-kids-14oz"
  | "sungait-polarized"
  | "baleaf-upf-shirt"
  | "nb-608"
  | "refresh-tears"
  | "imodium-ad"
  | "dramamine-kids"
  | "nite-ize-sbiner"
  | "yogasleep-rohm"
  | "mission-cooling-gaiter"
  | "foe-aloe-gel"
  | "hanes-socks-14pk"
  | "columbia-watertight"
  | "baleaf-rash-guard"
  | "bemece-stroller-cover"
  | "sbsox-compression"
  | "polecasa-laundry"
  | "bagsmart-toiletry"
  | "stasher-4pk"
  | "sahale-trail-mix"
  | "justins-packets"
  | "annies-bunny-snacks"
  | "stretch-island"
  | "dove-dark-chocolate"
  | "extra-gum"
  | "arctic-zone-16can"
  | "aden-anais-swaddle"
  | "easylunchboxes"
  | "sunx-towelettes"
  | "pampers-swaddlers"
  | "pampers-wipes-travel"
  | "hudson-burp"
  | "herschel-charlie"
  | "cruise-lanyard"
  | "momcozy-diaper-bag"
  | "simple-modern-kids-pack";

export type AmazonProduct = {
  id: AmazonProductId;
  name: string;
  /** One-line why-it-fits for a Disney family. No prices, ratings, or "cheaper" claims. */
  why: string;
  asin: string;
};

export type AmazonModuleVariant = "compact" | "deals-group";

export type AmazonModule = {
  /** Stable id for React keys and preview checks. */
  id: string;
  slug: string;
  /**
   * Place the box after the article section whose heading matches
   * this string (normalized). Omit on /deals groups, which are
   * rendered mid-page in a fixed slot.
   */
  afterHeading?: string;
  variant: AmazonModuleVariant;
  title: string;
  intro?: string;
  productIds: AmazonProductId[];
};

export const AMAZON_PRODUCTS: Record<AmazonProductId, AmazonProduct> = {
  "stroller-3dlite": {
    id: "stroller-3dlite",
    name: "Summer Infant 3Dlite Stroller",
    why: "A light umbrella stroller that folds compact and fits typical Disney park size limits.",
    asin: "B00O20OCVC",
  },
  "stroller-fan-amacool": {
    id: "stroller-fan-amacool",
    name: "AMACOOL Clip-On Stroller Fan",
    why: "Clips onto a stroller or wagon so little ones get a breeze in the Florida heat.",
    asin: "B085L71L9R",
  },
  "anker-zolo-20k": {
    id: "anker-zolo-20k",
    name: "Anker 20,000mAh Power Bank",
    why: "Covers a full park day of photos and wait times, with built-in cables so you don't forget a cord.",
    asin: "B0DT12DNVF",
  },
  "frogg-toggs-chilly-pad": {
    id: "frogg-toggs-chilly-pad",
    name: "FROGG TOGGS Chilly Pad Cooling Towels (2-Pack)",
    why: "Wet it at a fountain, wring it out, and wear it on the neck when the afternoon heat hits.",
    asin: "B08L5LXKGW",
  },
  "cloudten-ponchos-4pk": {
    id: "cloudten-ponchos-4pk",
    name: "CloudTen Rain Ponchos (4-Pack)",
    why: "A compact family pack you can toss in the park bag for Florida afternoon storms.",
    asin: "B0CP74JJ3Z",
  },
  "hydroflask-32oz": {
    id: "hydroflask-32oz",
    name: "Hydro Flask 32 oz With Straw Lid",
    why: "Keeps water cold through a long park day, with a leakproof straw you can use while walking.",
    asin: "B0BG6NRL86",
  },
  "thinkbaby-spf50": {
    id: "thinkbaby-spf50",
    name: "Thinkbaby SPF 50+ Mineral Sunscreen",
    why: "A mineral SPF 50+ lotion that works for kids and adults in the Florida sun.",
    asin: "B004CDQ73K",
  },
  "hiearcool-pouch-2pk": {
    id: "hiearcool-pouch-2pk",
    name: "Hiearcool Waterproof Phone Pouch (2-Pack)",
    why: "Keeps phones dry on water rides and in the rain; a 2-pack covers two adults.",
    asin: "B0BTHVCV49",
  },
  "bandaid-proheal": {
    id: "bandaid-proheal",
    name: "BAND-AID Pro Heal Blister Bandages",
    why: "Hydrocolloid pads to pack before a long park day starts to raise blisters.",
    asin: "B077TKLJ8T",
  },
  "autograph-castle": {
    id: "autograph-castle",
    name: "Castle Hardcover Autograph Book",
    why: "A compact hardcover book for character signatures and photos, ready before you get to the park.",
    asin: "B0FZYMW236",
  },
  "prohear-032-kids": {
    id: "prohear-032-kids",
    name: "PROHEAR 032 Kids Ear Muffs",
    why: "Soft kids' muffs for fireworks, parades, and loud shows, sized for about ages 3 to 12.",
    asin: "B07YRPX74G",
  },
  "bagsmart-cubes-6": {
    id: "bagsmart-cubes-6",
    name: "BAGSMART Packing Cubes (6-Set)",
    why: "Compression cubes that keep clothes organized in a suitcase and free up space for a park week.",
    asin: "B08Z7SLGMF",
  },
  "anker-cables-2pk": {
    id: "anker-cables-2pk",
    name: "Anker USB-C Charging Cables (6 ft, 2-Pack)",
    why: "A 2-pack of 6-foot USB-C cables covers the family at the resort and in the car.",
    asin: "B09LCJPZ1P",
  },
  "ugreen-car-charger": {
    id: "ugreen-car-charger",
    name: "UGREEN 130W 3-Port Car Charger",
    why: "A 3-port car charger keeps everyone's phones ready between parks on a driving day.",
    asin: "B0B3D9XW8X",
  },
  "anker-323-wall": {
    id: "anker-323-wall",
    name: "Anker 323 33W Dual-Port Wall Charger",
    why: "A compact dual-port cube charges two devices from one resort-room outlet.",
    asin: "B0B2MMYZPL",
  },
  "anker-nano-5k": {
    id: "anker-nano-5k",
    name: "Anker Nano 10,000mAh Power Bank",
    why: "A slim backup fits in a pocket when the big battery bank is in the stroller.",
    asin: "B0DGGKSV1X",
  },
  "fire-kids-tablet-8": {
    id: "fire-kids-tablet-8",
    name: "Amazon Kids Tablet 8",
    why: "A kid-friendly tablet with a case keeps phones free for Lightning Lane during long waits.",
    asin: "B0FLB3D1M9",
  },
  "soundcore-q20i": {
    id: "soundcore-q20i",
    name: "Soundcore Q20i Noise-Canceling Headphones",
    why: "Over-ear ANC headphones turn a long wait into a quieter movie or music break for kids.",
    asin: "B0CQXMXJC5",
  },
  "jisulife-handheld-fan": {
    id: "jisulife-handheld-fan",
    name: "JISULIFE Handheld Turbo Fan",
    why: "A USB-rechargeable handheld fan is a big help in hot afternoon lines.",
    asin: "B09YCQTTTG",
  },
  "sunday-adventure-hat": {
    id: "sunday-adventure-hat",
    name: "Sunday Afternoons Adventure Hat",
    why: "A wide-brim UPF hat shades faces and necks and leaves hands free for the stroller.",
    asin: "B00EADQQU6",
  },
  "sunbum-lip-spf30": {
    id: "sunbum-lip-spf30",
    name: "Sun Bum SPF 30 Lip Balm (3-Pack)",
    why: "SPF 30 lip balm is easy to toss in the park bag and easy for kids to forget without it.",
    asin: "B072KGPLX6",
  },
  "pedialyte-packets": {
    id: "pedialyte-packets",
    name: "Pedialyte Electrolyte Powder Packets",
    why: "A few packets are a compact way to add electrolytes on a hot day, if your pediatrician agrees.",
    asin: "B0C3863JBY",
  },
  "tylenol-kids-chewables": {
    id: "tylenol-kids-chewables",
    name: "Children's Tylenol Chewables",
    why: "Chewable acetaminophen is easier to pack than a liquid bottle for a park-day bag.",
    asin: "B01M09CQYM",
  },
  "zyrtec-kids-syrup": {
    id: "zyrtec-kids-syrup",
    name: "Children's Zyrtec Allergy Syrup",
    why: "Children's cetirizine covers seasonal allergy days, dosed as the label or your pediatrician directs.",
    asin: "B002DPUTRO",
  },
  "seaband-kids": {
    id: "seaband-kids",
    name: "Sea-Band Children's Motion Sickness Wristbands",
    why: "Drug-free acupressure bands are a reusable option for kids who get queasy on buses or rides.",
    asin: "B07GP7DCY3",
  },
  "purell-travel": {
    id: "purell-travel",
    name: "PURELL Advanced Hand Sanitizer (Travel Size)",
    why: "A small sanitizer bottle belongs in the park bag after snacks, rides, and restroom stops.",
    asin: "B00LUTZ474",
  },
  "jj-travel-firstaid": {
    id: "jj-travel-firstaid",
    name: "Johnson & Johnson Travel First Aid Kit",
    why: "A compact kit covers scrapes and cuts so you are not walking to First Aid for every little thing.",
    asin: "B01MRBI63M",
  },
  "aquaphor-baby-travel": {
    id: "aquaphor-baby-travel",
    name: "Aquaphor Baby Healing Ointment (Travel Tubes)",
    why: "Travel-size Aquaphor covers diaper rash and dry skin without packing a large jar.",
    asin: "B005FNR9ZG",
  },
  "osprey-daylite-cinch": {
    id: "osprey-daylite-cinch",
    name: "Osprey Daylite Cinch Backpack",
    why: "A compact daypack carries water, snacks, and ponchos without turning into an oversized bag.",
    asin: "B0CN1J2XBT",
  },
  "ziploc-gallon": {
    id: "ziploc-gallon",
    name: "Ziploc Gallon Freezer Bags",
    why: "Gallon bags keep wet clothes, snacks, and sandy shoes from soaking the rest of the park bag.",
    asin: "B0DGN9C8QF",
  },
  "travel-inspira-scale": {
    id: "travel-inspira-scale",
    name: "Travel Inspira Digital Luggage Scale",
    why: "A hanging scale helps you check bags before you leave the resort.",
    asin: "B01CNGXR6C",
  },
  "nature-valley-variety": {
    id: "nature-valley-variety",
    name: "Nature Valley Sweet and Salty Granola Bars",
    why: "Portable bars keep energy up between counter-service meals.",
    asin: "B08NGF28ZL",
  },
  "kind-minis": {
    id: "kind-minis",
    name: "KIND Minis Nut Bars Variety",
    why: "Small nut bars are an easy backup snack when a kid is hungry between meals.",
    asin: "B085WTJFFD",
  },
  "simple-modern-kids-14oz": {
    id: "simple-modern-kids-14oz",
    name: "Simple Modern Kids Water Bottle (14 oz)",
    why: "A leakproof 14-ounce kids bottle is easier to carry than a bulky adult flask.",
    asin: "B0B5YHCPJ6",
  },
  "sungait-polarized": {
    id: "sungait-polarized",
    name: "SUNGAIT Polarized Sunglasses",
    why: "Polarized lenses cut glare on bright park days, which matters when kids are in direct sun for hours.",
    asin: "B07MH4Q8HN",
  },
  "baleaf-upf-shirt": {
    id: "baleaf-upf-shirt",
    name: "BALEAF UPF 50+ Long-Sleeve Sun Shirt",
    why: "A lightweight UPF long-sleeve shirt weighs almost nothing and cuts down on sunburn.",
    asin: "B07QYTRDLH",
  },
  "nb-608": {
    id: "nb-608",
    name: "New Balance 608 Walking Shoes",
    why: "A supportive walking shoe is easier on feet after miles of park walking. Pick your family's size.",
    asin: "B07B3SF1NJ",
  },
  "refresh-tears": {
    id: "refresh-tears",
    name: "Refresh Plus Lubricating Eye Drops",
    why: "Single-use lubricating drops help with dry, tired eyes after a windy or air-conditioned park day.",
    asin: "B000YMFZEA",
  },
  "imodium-ad": {
    id: "imodium-ad",
    name: "Imodium A-D Caplets",
    why: "An over-the-counter anti-diarrheal is worth packing in a family first-aid kit, used as the label directs.",
    asin: "B01ASIAW4W",
  },
  "dramamine-kids": {
    id: "dramamine-kids",
    name: "Dramamine for Kids",
    why: "Kids' Dramamine is an OTC option for motion sickness, dosed as the label or your pediatrician directs.",
    asin: "B0DSR9DFR2",
  },
  "nite-ize-sbiner": {
    id: "nite-ize-sbiner",
    name: "Nite Ize S-Biner Dual Carabiner",
    why: "A dual-carabiner keeps car keys clipped to a bag so they are harder to drop in a crowded park.",
    asin: "B000WUIGYA",
  },
  "yogasleep-rohm": {
    id: "yogasleep-rohm",
    name: "Yogasleep Rohm Portable Sound Machine",
    why: "A compact white-noise machine helps little kids sleep in a bright or noisy resort room.",
    asin: "B01D50RZQI",
  },
  "mission-cooling-gaiter": {
    id: "mission-cooling-gaiter",
    name: "MISSION Cooling Neck Gaiter",
    why: "A UPF cooling gaiter stays wet and cool around the neck in hot afternoon lines.",
    asin: "B00JE5FGBU",
  },
  "foe-aloe-gel": {
    id: "foe-aloe-gel",
    name: "Fruit of the Earth Aloe Vera Gel",
    why: "A simple aloe gel soothes sun-exposed skin back at the resort after a long park day.",
    asin: "B0009VNI40",
  },
  "hanes-socks-14pk": {
    id: "hanes-socks-14pk",
    name: "Hanes Moisture-Wicking Athletic Socks (14-Pack)",
    why: "Extra moisture-wicking socks matter after miles of walking. Pick the size pack that fits your family.",
    asin: "B0BXT5G47Z",
  },
  "columbia-watertight": {
    id: "columbia-watertight",
    name: "Columbia Watertight II Rain Jacket",
    why: "A packable rain jacket is more comfortable than a poncho if a storm lasts more than a few minutes. Pick your size.",
    asin: "B00DQYWIHA",
  },
  "baleaf-rash-guard": {
    id: "baleaf-rash-guard",
    name: "BALEAF UPF 50+ Rash Guard",
    why: "A lightweight rash guard works as a swim shirt or cover-up and adds sun protection in the water.",
    asin: "B085NTKMT9",
  },
  "bemece-stroller-cover": {
    id: "bemece-stroller-cover",
    name: "Universal Stroller Rain Cover",
    why: "A lightweight clear cover keeps a stroller dry in a sudden shower without adding much bag weight.",
    asin: "B07CNXQ65H",
  },
  "sbsox-compression": {
    id: "sbsox-compression",
    name: "SB SOX Compression Socks",
    why: "Compression socks can help tired legs on travel days and long park walks. Check the size chart.",
    asin: "B01LA8QK68",
  },
  "polecasa-laundry": {
    id: "polecasa-laundry",
    name: "Polecasa Mesh Laundry Bag",
    why: "A mesh laundry bag keeps wet or dirty clothes separate from clean packing cubes at the resort.",
    asin: "B07CVS6LVP",
  },
  "bagsmart-toiletry": {
    id: "bagsmart-toiletry",
    name: "BAGSMART Clear TSA Toiletry Bag (2-Pack)",
    why: "A quart-size clear bag makes airport security faster and keeps resort toiletries contained.",
    asin: "B0BFR2C7Y1",
  },
  "stasher-4pk": {
    id: "stasher-4pk",
    name: "Stasher Reusable Silicone Bags (4-Pack)",
    why: "Reusable silicone bags hold snacks and wet items and pack flatter than hard containers.",
    asin: "B0CZ4N56D1",
  },
  "sahale-trail-mix": {
    id: "sahale-trail-mix",
    name: "Sahale Snacks Classic Fruit and Nut Trail Mix",
    why: "Single-serve trail mix pouches are an easy protein-and-fruit snack between meals.",
    asin: "B00D8VGDA4",
  },
  "justins-packets": {
    id: "justins-packets",
    name: "Justin's Peanut Butter Squeeze Packs",
    why: "Individual squeeze packs travel well and pair with fruit, crackers, or a rice cake.",
    asin: "B00E1XPY3A",
  },
  "annies-bunny-snacks": {
    id: "annies-bunny-snacks",
    name: "Annie's Organic Bunny Snack Packs",
    why: "Individually wrapped cheddar crackers and grahams are a familiar kid snack for the park bag.",
    asin: "B0BQTL31PR",
  },
  "stretch-island": {
    id: "stretch-island",
    name: "Stretch Island Fruit Strips Variety",
    why: "Fruit strips are a no-mess dried-fruit snack that holds up in a hot park bag.",
    asin: "B08JG2W24S",
  },
  "dove-dark-chocolate": {
    id: "dove-dark-chocolate",
    name: "Dove Dark Chocolate Promises (2-Pack)",
    why: "Individually wrapped dark chocolate squares are an easy treat or blood-sugar backup.",
    asin: "B01E5WS3BG",
  },
  "extra-gum": {
    id: "extra-gum",
    name: "EXTRA Spearmint Sugar-Free Gum",
    why: "A few packs of gum help with dry mouths, lines, and motion on buses or boats.",
    asin: "B001NI0MQ0",
  },
  "arctic-zone-16can": {
    id: "arctic-zone-16can",
    name: "Titan by Arctic Zone Soft-Sided Cooler",
    why: "A soft cooler keeps fruit, drinks, and leftovers cold on a travel day or in a resort fridge overflow.",
    asin: "B0BLM3MK31",
  },
  "aden-anais-swaddle": {
    id: "aden-anais-swaddle",
    name: "aden + anais Muslin Swaddle Blankets (4-Pack)",
    why: "A lightweight muslin blanket works as a stroller cover, nursing cover, or nap blanket.",
    asin: "B08L6XBG9R",
  },
  "easylunchboxes": {
    id: "easylunchboxes",
    name: "Bentgo Easyboxes Snack Containers (4-Pack)",
    why: "Compartment containers keep crackers, fruit, and cheese from getting crushed in the park bag.",
    asin: "B004S129AQ",
  },
  "sunx-towelettes": {
    id: "sunx-towelettes",
    name: "Eagle Wipes SPF 50 Mineral Sunscreen Wipes",
    why: "Single-use sunscreen wipes are easier to use on squirmy kids than another bottle of lotion.",
    asin: "B0DB63D1NY",
  },
  "pampers-swaddlers": {
    id: "pampers-swaddlers",
    name: "Pampers Swaddlers Diapers",
    why: "Pack the size your child already wears, plus a few extras, so you are not hunting a store mid-day.",
    asin: "B08V6T37X5",
  },
  "pampers-wipes-travel": {
    id: "pampers-wipes-travel",
    name: "Pampers Sensitive Wipes Travel Packs",
    why: "Travel-size wipes packs are easier to stash in a park bag than a bulky home dispenser.",
    asin: "B076ZWXX7C",
  },
  "hudson-burp": {
    id: "hudson-burp",
    name: "Hudson Baby Cotton Burp Cloths",
    why: "A few extra burp cloths double as bibs and cleanup rags after snacks or a sticky ride.",
    asin: "B01NCUNV8Z",
  },
  "herschel-charlie": {
    id: "herschel-charlie",
    name: "Herschel Charlie Cardholder Wallet",
    why: "A slim cardholder keeps a child's spending money and a park ticket in one small pouch.",
    asin: "B0C3B1YFMR",
  },
  "cruise-lanyard": {
    id: "cruise-lanyard",
    name: "Cruise On Lanyard with ID Holder (2-Pack)",
    why: "A lanyard with a waterproof badge holder keeps tickets, a room key, or a little cash on a child.",
    asin: "B074TSGTY2",
  },
  "momcozy-diaper-bag": {
    id: "momcozy-diaper-bag",
    name: "Momcozy Diaper Bag Backpack",
    why: "A backpack-style diaper bag with a changing pad keeps baby gear organized without a huge tote.",
    asin: "B0GVYGPSN7",
  },
  "simple-modern-kids-pack": {
    id: "simple-modern-kids-pack",
    name: "Simple Modern Kids Backpack",
    why: "A small kids backpack lets a school-age child carry their own water, snacks, and a poncho.",
    asin: "B0C3NKXRQ8",
  },
};


export const FAMILY_PACK_IDS: AmazonProductId[] = [
  "stroller-3dlite",
  "stroller-fan-amacool",
  "anker-zolo-20k",
  "frogg-toggs-chilly-pad",
  "cloudten-ponchos-4pk",
  "hydroflask-32oz",
  "thinkbaby-spf50",
  "hiearcool-pouch-2pk",
  "bandaid-proheal",
  "autograph-castle",
];

export const KIDS_PACK_IDS: AmazonProductId[] = [
  ...FAMILY_PACK_IDS,
  "prohear-032-kids",
];

export const AMAZON_MODULES: AmazonModule[] = [
  // Family packing list: 3 compact boxes, mid-article, no top-of-page list.
  {
    id: "pack-power",
    slug: "disney-world-packing-list",
    afterHeading: "Electronics and Chargers",
    variant: "compact",
    title: "Our picks: Power and Phones",
    productIds: ["anker-zolo-20k", "hiearcool-pouch-2pk"],
  },
  {
    id: "pack-heat",
    slug: "disney-world-packing-list",
    afterHeading: "Sun Protection and Hydration",
    variant: "compact",
    title: "Our picks: Heat and Sun",
    productIds: [
      "stroller-fan-amacool",
      "frogg-toggs-chilly-pad",
      "thinkbaby-spf50",
      "hydroflask-32oz",
    ],
  },
  {
    id: "pack-kids",
    slug: "disney-world-packing-list",
    afterHeading: "Essentials for Babies and Toddlers",
    variant: "compact",
    title: "Our picks: Little Kids",
    productIds: ["stroller-3dlite", "autograph-castle"],
  },
  // Kids packing list: 3 compact boxes after the matching checklist sections.
  {
    id: "pack-kids-essentials",
    slug: "disney-world-packing-list-kids",
    afterHeading: "For Every Kid",
    variant: "compact",
    title: "Our picks: Heat, Rain, and Water",
    productIds: [
      "thinkbaby-spf50",
      "frogg-toggs-chilly-pad",
      "cloudten-ponchos-4pk",
      "hydroflask-32oz",
    ],
  },
  {
    id: "pack-kids-toddler",
    slug: "disney-world-packing-list-kids",
    afterHeading: "Ages 2 to 4",
    variant: "compact",
    title: "Our picks: Ages 2 to 4",
    productIds: ["stroller-3dlite", "stroller-fan-amacool", "prohear-032-kids"],
  },
  {
    id: "pack-kids-school",
    slug: "disney-world-packing-list-kids",
    afterHeading: "Ages 5 to 8",
    variant: "compact",
    title: "Our picks: Ages 5 to 8",
    productIds: ["anker-zolo-20k", "hiearcool-pouch-2pk", "autograph-castle"],
  },
  // /deals: mid-page, three compact groups instead of one large grid.
  {
    id: "deals-heat",
    slug: "deals",
    variant: "deals-group",
    title: "Our picks: Heat and Sun",
    productIds: [
      "stroller-fan-amacool",
      "frogg-toggs-chilly-pad",
      "thinkbaby-spf50",
      "hydroflask-32oz",
    ],
  },
  {
    id: "deals-rain",
    slug: "deals",
    variant: "deals-group",
    title: "Our picks: Rain and Water Rides",
    productIds: ["cloudten-ponchos-4pk", "hiearcool-pouch-2pk"],
  },
  {
    id: "deals-park",
    slug: "deals",
    variant: "deals-group",
    title: "Our picks: Park-Day Basics",
    productIds: [
      "stroller-3dlite",
      "anker-zolo-20k",
      "bandaid-proheal",
      "autograph-castle",
    ],
  },
  // Other posts: one compact box mid-article, next to a practical section.
  {
    id: "toddler-tips",
    slug: "disney-world-rides-for-toddlers-and-preschoolers",
    afterHeading: "Practical Tips for Riding With Little Kids",
    variant: "compact",
    title: "Our picks: A Toddler Park Day",
    productIds: [
      "stroller-3dlite",
      "stroller-fan-amacool",
      "prohear-032-kids",
      "thinkbaby-spf50",
    ],
  },
  {
    id: "baby-stroller",
    slug: "disney-world-with-baby-toddler",
    afterHeading: "The Stroller Question: Bring Your Own",
    variant: "compact",
    title: "Our picks: Strollers",
    productIds: ["stroller-3dlite", "stroller-fan-amacool"],
  },
  {
    id: "baby-dressing",
    slug: "disney-world-with-baby-toddler",
    afterHeading: "Dressing Your Toddler for Disney",
    variant: "compact",
    title: "Our picks: Sun and Rain",
    productIds: ["thinkbaby-spf50", "cloudten-ponchos-4pk"],
  },
  {
    id: "mk-heat",
    slug: "magic-kingdom-with-kids-rides-by-height",
    afterHeading: "Heat, Crowds, and Safety Tips",
    variant: "compact",
    title: "Our picks: A Magic Kingdom Day",
    productIds: [
      "stroller-fan-amacool",
      "frogg-toggs-chilly-pad",
      "cloudten-ponchos-4pk",
      "anker-zolo-20k",
    ],
  },
  {
    id: "epcot-weather",
    slug: "epcot-with-kids-rides-by-height",
    afterHeading: "Walking, Weather and Safety Tips",
    variant: "compact",
    title: "Our picks: An EPCOT Day",
    productIds: [
      "stroller-fan-amacool",
      "frogg-toggs-chilly-pad",
      "cloudten-ponchos-4pk",
      "anker-zolo-20k",
    ],
  },
  {
    id: "ak-heat",
    slug: "animal-kingdom-with-kids-rides-by-height",
    afterHeading: "Heat, Shade and Safety Tips",
    variant: "compact",
    title: "Our picks: An Animal Kingdom Day",
    productIds: [
      "stroller-fan-amacool",
      "frogg-toggs-chilly-pad",
      "cloudten-ponchos-4pk",
      "anker-zolo-20k",
    ],
  },
  {
    id: "universal-tips",
    slug: "universal-orlando-parks-with-kids",
    afterHeading: "Practical Tips for Universal with Little Kids",
    variant: "compact",
    title: "Our picks: A Universal Day",
    productIds: [
      "stroller-3dlite",
      "cloudten-ponchos-4pk",
      "hiearcool-pouch-2pk",
      "anker-zolo-20k",
    ],
  },
  {
    id: "universal-bring",
    slug: "universal-orlando-height-requirements",
    afterHeading: "What to Bring to Universal Orlando",
    variant: "compact",
    title: "Our picks: A Universal Park Day",
    productIds: ["anker-zolo-20k", "frogg-toggs-chilly-pad", "cloudten-ponchos-4pk"],
  },
  // Remaining 17 live blog posts (100% blog coverage)
  {
    id: "char-dining-kids",
    slug: "best-disney-world-character-dining-kids",
    variant: "compact",
    title: "Our picks: Character Dining & Park Day",
    productIds: ["autograph-castle", "thinkbaby-spf50", "anker-zolo-20k", "hydroflask-32oz"],
  },
  {
    id: "char-dining-book",
    slug: "how-to-book-disney-character-dining",
    variant: "compact",
    title: "Our picks: Character Meal Essentials",
    productIds: ["autograph-castle", "anker-zolo-20k", "stroller-fan-amacool", "hydroflask-32oz"],
  },
  {
    id: "epic-kids-height",
    slug: "epic-universe-with-kids-rides-by-height",
    variant: "compact",
    title: "Our picks: An Epic Universe Family Day",
    productIds: ["anker-zolo-20k", "frogg-toggs-chilly-pad", "cloudten-ponchos-4pk", "prohear-032-kids"],
  },
  {
    id: "epic-tickets",
    slug: "epic-universe-tickets-guide",
    variant: "compact",
    title: "Our picks: Epic Universe Park-Day Basics",
    productIds: ["anker-zolo-20k", "hydroflask-32oz", "cloudten-ponchos-4pk", "frogg-toggs-chilly-pad"],
  },
  {
    id: "epic-ranked",
    slug: "epic-universe-rides-ranked-guide",
    variant: "compact",
    title: "Our picks: Epic Universe Ride Day",
    productIds: ["anker-zolo-20k", "frogg-toggs-chilly-pad", "hiearcool-pouch-2pk", "prohear-032-kids"],
  },
  {
    id: "epic-1day",
    slug: "epic-universe-1-day-plan",
    variant: "compact",
    title: "Our picks: Full-Day Epic Universe Gear",
    productIds: ["anker-zolo-20k", "frogg-toggs-chilly-pad", "hydroflask-32oz", "bandaid-proheal"],
  },
  {
    id: "how-many-rides",
    slug: "how-many-rides-orlando-theme-parks",
    variant: "compact",
    title: "Our picks: Multi-Park Orlando Essentials",
    productIds: ["stroller-fan-amacool", "anker-zolo-20k", "frogg-toggs-chilly-pad", "cloudten-ponchos-4pk"],
  },
  {
    id: "ioa-kids-height",
    slug: "islands-of-adventure-with-kids-rides-by-height",
    variant: "compact",
    title: "Our picks: Islands of Adventure & Water Rides",
    productIds: ["hiearcool-pouch-2pk", "cloudten-ponchos-4pk", "frogg-toggs-chilly-pad", "anker-zolo-20k"],
  },
  {
    id: "usf-kids-height",
    slug: "universal-studios-florida-with-kids-rides-by-height",
    afterHeading: "Child Swap, Strollers, and Lockers: Practical Parent Rules",
    variant: "compact",
    title: "Our picks: A Universal Studios Florida Day",
    productIds: ["anker-zolo-20k", "stroller-fan-amacool", "simple-modern-kids-14oz", "cloudten-ponchos-4pk"],
  },
  {
    id: "universal-toddlers-gear",
    slug: "universal-orlando-with-toddlers",
    afterHeading: "Practical tips for a toddler day at Universal",
    variant: "compact",
    title: "Our picks: Universal Orlando with Toddlers",
    productIds: ["stroller-3dlite", "stroller-fan-amacool", "prohear-032-kids", "simple-modern-kids-14oz"],
  },
  {
    id: "legoland-heights",
    slug: "legoland-florida-rides-by-height",
    variant: "compact",
    title: "Our picks: A LEGOLAND Florida Day",
    productIds: ["thinkbaby-spf50", "stroller-fan-amacool", "hydroflask-32oz", "prohear-032-kids"],
  },
  {
    id: "disney-vs-universal",
    slug: "disney-vs-universal-with-kids-2026",
    variant: "compact",
    title: "Our picks: Disney & Universal Park Basics",
    productIds: ["stroller-3dlite", "anker-zolo-20k", "frogg-toggs-chilly-pad", "cloudten-ponchos-4pk"],
  },
  {
    id: "universal-summer-2026",
    slug: "universal-orlando-summer-2026",
    variant: "compact",
    title: "Our picks: Beat the Orlando Summer Heat",
    productIds: ["frogg-toggs-chilly-pad", "stroller-fan-amacool", "thinkbaby-spf50", "hydroflask-32oz"],
  },
  {
    id: "best-time-disney",
    slug: "best-time-visit-disney-world-2026",
    variant: "compact",
    title: "Our picks: Year-Round Orlando Weather Gear",
    productIds: ["cloudten-ponchos-4pk", "frogg-toggs-chilly-pad", "anker-zolo-20k", "thinkbaby-spf50"],
  },
  {
    id: "disney-world-guide-gear",
    slug: "disney-world-guide",
    variant: "compact",
    title: "Our picks: Disney World Family Essentials",
    productIds: ["stroller-3dlite", "anker-zolo-20k", "frogg-toggs-chilly-pad", "cloudten-ponchos-4pk"],
  },
  {
    id: "free-things-disney",
    slug: "free-things-disney-world",
    variant: "compact",
    title: "Our picks: Budget-Friendly Park Basics",
    productIds: ["hydroflask-32oz", "anker-zolo-20k", "thinkbaby-spf50", "autograph-castle"],
  },
  {
    id: "mk-under-40",
    slug: "best-magic-kingdom-rides-kids-under-40-inches",
    variant: "compact",
    title: "Our picks: Magic Kingdom Under 40 Inches",
    productIds: ["stroller-3dlite", "stroller-fan-amacool", "prohear-032-kids", "autograph-castle"],
  },
  {
    id: "beat-crowds",
    slug: "beat-disney-world-crowds",
    variant: "compact",
    title: "Our picks: Rope-Drop to Fireworks Gear",
    productIds: ["anker-zolo-20k", "bandaid-proheal", "frogg-toggs-chilly-pad", "hydroflask-32oz"],
  },
  {
    id: "closures-march-2026",
    slug: "orlando-closures-march-2026",
    variant: "compact",
    title: "Our picks: Orlando Park-Day Essentials",
    productIds: ["anker-zolo-20k", "cloudten-ponchos-4pk", "hydroflask-32oz", "bandaid-proheal"],
  },
  // Utility & hub pages
  {
    id: "rides-hub-gear",
    slug: "rides",
    variant: "compact",
    title: "Park-Day Essentials Parents Actually Pack",
    intro: "Once you know what your kids can ride, these are the four items families use most on a full Orlando park day.",
    productIds: ["anker-zolo-20k", "stroller-fan-amacool", "frogg-toggs-chilly-pad", "cloudten-ponchos-4pk"],
  },
  {
    id: "parks-hub-gear",
    slug: "parks",
    variant: "compact",
    title: "Our Top Orlando Park-Day Picks",
    intro: "Parent-tested gear that works across Disney World, Universal Orlando, Epic Universe, SeaWorld, and LEGOLAND.",
    productIds: ["stroller-3dlite", "anker-zolo-20k", "hydroflask-32oz", "thinkbaby-spf50"],
  },
  {
    id: "char-dining-hub-gear",
    slug: "character-dining",
    variant: "compact",
    title: "Character Dining & Park-Day Picks",
    intro: "Bring an autograph book before your meal and keep phones charged for character photos all day.",
    productIds: ["autograph-castle", "anker-zolo-20k", "thinkbaby-spf50", "hydroflask-32oz"],
  },
  {
    id: "rides-preset-gear",
    slug: "rides-for",
    variant: "compact",
    title: "Park-Day Gear for Families",
    intro: "Helpful basics for long lines, loud queues, and Florida heat.",
    productIds: ["stroller-fan-amacool", "prohear-032-kids", "frogg-toggs-chilly-pad", "anker-zolo-20k"],
  },
  {
    id: "packing-checklist-gear",
    slug: "packing-checklist",
    variant: "compact",
    title: "Top-Rated Gear From This Checklist",
    intro: "Our most-recommended items from the printable checklist above.",
    productIds: [
      "anker-zolo-20k",
      "stroller-fan-amacool",
      "frogg-toggs-chilly-pad",
      "cloudten-ponchos-4pk",
      "thinkbaby-spf50",
      "hydroflask-32oz",
    ],
  },
];

function normalizeHeading(value: string): string {
  return value
    .toLowerCase()
    .replace(/[’']/g, "'")
    .replace(/[–—]/g, "-")
    .replace(/[^a-z0-9]+/g, " ")
    .trim();
}

const MODULES_BY_SLUG: Record<string, AmazonModule[]> = AMAZON_MODULES.reduce(
  (acc, module) => {
    (acc[module.slug] ||= []).push(module);
    return acc;
  },
  {} as Record<string, AmazonModule[]>,
);

export function getAmazonModulesForSlug(slug: string): AmazonModule[] {
  return MODULES_BY_SLUG[slug] ?? [];
}

export function findAmazonModuleAfterHeading(
  slug: string,
  heading: string,
): AmazonModule | undefined {
  const needle = normalizeHeading(heading);
  if (!needle) return undefined;
  return getAmazonModulesForSlug(slug).find((module) => {
    if (!module.afterHeading) return false;
    const target = normalizeHeading(module.afterHeading);
    return needle === target || needle.startsWith(target);
  });
}

export function getAmazonProduct(id: AmazonProductId): AmazonProduct {
  return AMAZON_PRODUCTS[id];
}

export function amazonProductUrl(asin: string, tag: string = AMAZON_ASSOCIATE_TAG): string {
  return `https://www.amazon.com/dp/${asin}?tag=${tag}`;
}

export function productsForModule(module: AmazonModule): AmazonProduct[] {
  return module.productIds.map(getAmazonProduct);
}

/** Page-type tracking IDs inside the same Associates account. */
export const AMAZON_TAG_BY_SLUG: Record<string, string> = {
  // Packing lists & printable checklist
  "disney-world-packing-list": "pyp-pack-20",
  "disney-world-packing-list-kids": "pyp-pack-kids-20",
  "packing-checklist": "pyp-pack-20",

  // Deals page
  deals: "pyp-deals-20",

  // Toddler / baby / under-40 guides
  "disney-world-rides-for-toddlers-and-preschoolers": "pyp-toddler-20",
  "disney-world-with-baby-toddler": "pyp-toddler-20",
  "best-magic-kingdom-rides-kids-under-40-inches": "pyp-toddler-20",
  "universal-orlando-with-toddlers": "pyp-toddler-20",

  // Ride height finder, presets & height guides
  rides: "pyp-heights-20",
  "rides-for": "pyp-heights-20",
  "magic-kingdom-with-kids-rides-by-height": "pyp-heights-20",
  "epcot-with-kids-rides-by-height": "pyp-heights-20",
  "animal-kingdom-with-kids-rides-by-height": "pyp-heights-20",
  "universal-orlando-height-requirements": "pyp-heights-20",
  "how-many-rides-orlando-theme-parks": "pyp-heights-20",
  "islands-of-adventure-with-kids-rides-by-height": "pyp-heights-20",
  "universal-studios-florida-with-kids-rides-by-height": "pyp-heights-20",
  "epic-universe-with-kids-rides-by-height": "pyp-heights-20",
  "epic-universe-rides-ranked-guide": "pyp-heights-20",
  "legoland-florida-rides-by-height": "pyp-heights-20",

  // Park hubs, character dining & general planning guides
  parks: "pyp-gear-20",
  "character-dining": "pyp-gear-20",
  "universal-orlando-parks-with-kids": "pyp-gear-20",
  "best-disney-world-character-dining-kids": "pyp-gear-20",
  "how-to-book-disney-character-dining": "pyp-gear-20",
  "disney-vs-universal-with-kids-2026": "pyp-gear-20",
  "universal-orlando-summer-2026": "pyp-gear-20",
  "epic-universe-tickets-guide": "pyp-gear-20",
  "epic-universe-1-day-plan": "pyp-gear-20",
  "best-time-visit-disney-world-2026": "pyp-gear-20",
  "disney-world-guide": "pyp-gear-20",
  "free-things-disney-world": "pyp-gear-20",
  "beat-disney-world-crowds": "pyp-gear-20",
  "orlando-closures-march-2026": "pyp-gear-20",
};

export function getAmazonTagForSlug(slug?: string | null): string {
  if (!slug) return AMAZON_ASSOCIATE_TAG;
  return AMAZON_TAG_BY_SLUG[slug] ?? AMAZON_ASSOCIATE_TAG;
}

/** Former product ASINs that should resolve to a current catalog pick. */
const ASIN_ALIASES: Record<string, AmazonProductId> = {
  B005IHT94S: "thinkbaby-spf50",
  B09KV1QTQ8: "hydroflask-32oz",
  B08866RDYK: "stroller-fan-amacool",
  B0D14VV1JL: "bandaid-proheal",
  B077TQL1WG: "bandaid-proheal",
  B077TQL1WL: "bandaid-proheal",
  B077TQRHC3: "bandaid-proheal",
  B09HRW7ZHB: "frogg-toggs-chilly-pad",
  B0D7GCYHD5: "cloudten-ponchos-4pk",
  B0F8J4WK57: "anker-nano-5k",
  B00E4NYQK4: "sungait-polarized",
  B000P6GQ2C: "nb-608",
  B000052YPM: "refresh-tears",
  B000GCCO5O: "imodium-ad",
  B000GG7H4A: "dramamine-kids",
  B001E8XJ66: "nite-ize-sbiner",
  B07PNR99L3: "yogasleep-rohm",
  B088TXW27T: "mission-cooling-gaiter",
  B0FYHVSZF4: "columbia-watertight",
  B07BMJVQSQ: "dove-dark-chocolate",
  B003SPMZFW: "sunx-towelettes",
  B07FDNPK7K: "pampers-swaddlers",
  B08FFNRVRH: "simple-modern-kids-pack",
};

const ASIN_TO_PRODUCT: Record<string, AmazonProductId> = {
  ...Object.fromEntries(
    Object.values(AMAZON_PRODUCTS).map((product) => [product.asin, product.id]),
  ),
  ...ASIN_ALIASES,
};

/**
 * Normalized Amazon search keys (spaces, lowercase) that have a clear
 * catalog pick. Unmapped searches are unlinked.
 */
const SEARCH_KEY_TO_PRODUCT: Record<string, AmazonProductId> = {
  "cooling towel kids": "frogg-toggs-chilly-pad",
  "cooling towel": "frogg-toggs-chilly-pad",
  "kids rain poncho": "cloudten-ponchos-4pk",
  "rain poncho": "cloudten-ponchos-4pk",
  "lightweight rain poncho": "cloudten-ponchos-4pk",
  "stroller fan": "stroller-fan-amacool",
  "usb stroller fan": "stroller-fan-amacool",
  "stroller fan with clip": "stroller-fan-amacool",
  "clip on stroller fan rechargeable": "stroller-fan-amacool",
  "kids insulated water bottle leakproof": "simple-modern-kids-14oz",
  "disposable rain ponchos family pack": "cloudten-ponchos-4pk",
  "kids ear protection earmuffs": "prohear-032-kids",
  "kids ear muffs": "prohear-032-kids",
  "lightweight travel stroller": "stroller-3dlite",
  "travel stroller": "stroller-3dlite",
  "waterproof phone pouch": "hiearcool-pouch-2pk",
  "waterproof phone pouch or dry bag": "hiearcool-pouch-2pk",
  "packing cubes travel organizers": "bagsmart-cubes-6",
  "packing cubes": "bagsmart-cubes-6",
  "packing cubes or compression sacks": "bagsmart-cubes-6",
};

export function isAmazonUrl(href: string): boolean {
  try {
    const host = new URL(href).hostname.replace(/^www\./, "");
    return host === "amazon.com" || host.endsWith(".amazon.com") || host === "amzn.to" || host.endsWith(".amzn.to");
  } catch {
    return /amazon\.com|amzn\.to/i.test(href);
  }
}

export function extractAmazonAsin(href: string): string | null {
  const patterns = [
    /\/(?:dp|gp\/product|gp\/aw\/d|d)\/([A-Z0-9]{10})/i,
    /[?&]asin=([A-Z0-9]{10})/i,
  ];
  for (const pattern of patterns) {
    const match = href.match(pattern);
    if (match) return match[1].toUpperCase();
  }
  return null;
}

export function normalizeAmazonSearchKey(raw: string): string {
  let value = raw.replace(/\+/g, " ");
  try {
    value = decodeURIComponent(value);
  } catch {
    // keep the plus-normalized form
  }
  return value.toLowerCase().replace(/[_-]+/g, " ").replace(/\s+/g, " ").trim();
}

export function extractAmazonSearchKey(href: string): string | null {
  try {
    const url = new URL(href);
    const key = url.searchParams.get("k") || url.searchParams.get("field-keywords");
    return key ? normalizeAmazonSearchKey(key) : null;
  } catch {
    const match = href.match(/[?&](?:k|field-keywords)=([^&]+)/i);
    return match ? normalizeAmazonSearchKey(match[1]) : null;
  }
}

export function productIdForAsin(asin: string): AmazonProductId | undefined {
  return ASIN_TO_PRODUCT[asin.toUpperCase()];
}

export function productIdForSearchKey(key: string): AmazonProductId | undefined {
  return SEARCH_KEY_TO_PRODUCT[normalizeAmazonSearchKey(key)];
}

/**
 * Route an Amazon href through the catalog.
 * Returns a /dp/ASIN?tag=PAGE_TAG URL, or null to unlink and keep the text.
 */
export function resolveAmazonHref(href: string, slug?: string | null): string | null {
  if (!isAmazonUrl(href)) return href;
  const tag = getAmazonTagForSlug(slug);
  const asin = extractAmazonAsin(href);
  if (asin) {
    const id = productIdForAsin(asin);
    return id ? amazonProductUrl(AMAZON_PRODUCTS[id].asin, tag) : null;
  }
  const key = extractAmazonSearchKey(href);
  if (key) {
    const id = productIdForSearchKey(key);
    return id ? amazonProductUrl(AMAZON_PRODUCTS[id].asin, tag) : null;
  }
  return null;
}
