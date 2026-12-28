import type { Metadata } from "next";
import Link from "next/link";
import { AmazonProductModules } from "@/components/AmazonProductModule";
import { AFFILIATE_LINKS } from "@/config/affiliate-links";
import { createPageMetadata } from "@/lib/seo";
import PrintChecklistButton from "./PrintChecklistButton";

export const metadata: Metadata = createPageMetadata({
  title: "Free Printable Orlando Park Packing Checklist (2026–2027 PDF)",
  description:
    "Download or print our free 1-page Orlando theme park packing checklist for Disney World, Universal Orlando, Epic Universe, SeaWorld & LEGOLAND with kids.",
  path: "/packing-checklist",
  keywords: [
    "printable disney world packing list",
    "orlando theme park packing checklist pdf",
    "universal orlando packing list kids",
    "epic universe packing checklist",
  ],
});

const SECTIONS = [
  {
    title: "Park-Day Bag Essentials",
    items: [
      "Portable phone charger (20,000mAh) + charging cables",
      "Insulated reusable water bottles (1 per person)",
      "Comfortable broken-in walking shoes + extra socks",
      "Blister bandages / hydrocolloid patches",
      "Park snacks (granola bars, crackers, fruit pouches)",
      "Travel hand sanitizer & wet wipes",
      "Mini first-aid kit (kids' pain reliever, Band-Aids)",
      "Gallon Ziploc bags (wet clothes & leftover snacks)",
      "Lightweight park backpack or belt bag",
    ],
  },
  {
    title: "Florida Heat, Sun & Rain",
    items: [
      "Broad-spectrum SPF 50+ sunscreen + SPF lip balm",
      "Cooling towels (1 per family member)",
      "Clip-on stroller fan or handheld rechargeable fan",
      "Compact rain ponchos (pack ahead to skip $12 park ponchos)",
      "Waterproof phone pouches (for water rides & afternoon downpours)",
      "Sunglasses & wide-brim sun hats",
      "Electrolyte packets (Pedialyte / Liquid I.V.)",
    ],
  },
  {
    title: "Babies, Toddlers & Kids",
    items: [
      "Lightweight travel stroller (check Disney & Universal size limits)",
      "Stroller rain cover + bright ribbon/tag to spot it in stroller parking",
      "Kids' noise-reducing earmuffs (fireworks & loud rides)",
      "Extra change of clothes for younger kids",
      "Diapers, swim diapers, wipes & portable changing pad",
      "Autograph book + thick clickable Sharpie marker",
      "Spill-proof kids' water bottles or sippy cups",
      "Light sweatshirt for cold indoor A/C shows & dining",
    ],
  },
  {
    title: "Pre-Trip & Tech Checklist",
    items: [
      "Measure each child in park shoes & check rides by height",
      "Link park tickets & dining reservations in Disney / Universal apps",
      "Screenshot ticket barcodes & hotel confirmation for offline access",
      "Pack MagicBands or lanyard for Universal Express / hotel keys",
      "Book Disney character dining 60 days ahead at 6:00 AM ET",
      "Compare authorized discount park tickets before buying at the gate",
    ],
  },
];

export default function PackingChecklistPage() {
  return (
    <div className="checklist-page">
      <header className="checklist-header">
        <p className="checklist-kicker">Free Printable Family Resource</p>
        <h1>Orlando Theme Park Packing Checklist</h1>
        <p className="checklist-subtitle">
          Everything families actually use at Disney World, Universal Orlando, Epic Universe,
          SeaWorld, and LEGOLAND — on one clean page.
        </p>
        <div className="checklist-actions no-print">
          <a
            href="/downloads/planyourpark-packing-checklist.pdf"
            download="PlanYourPark-Orlando-Packing-Checklist.pdf"
            className="checklist-btn checklist-btn-primary"
          >
            Download 1-Page PDF →
          </a>
          <PrintChecklistButton />
          <Link href="/rides/" className="checklist-btn checklist-btn-ghost">
            Check Kids&apos; Ride Heights
          </Link>
        </div>
      </header>

      <div className="checklist-grid">
        {SECTIONS.map((section) => (
          <section key={section.title} className="checklist-card">
            <h2>{section.title}</h2>
            <ul>
              {section.items.map((item) => (
                <li key={item}>
                  <span className="checklist-box" aria-hidden="true" />
                  <span>{item}</span>
                </li>
              ))}
            </ul>
          </section>
        ))}
      </div>

      <section className="checklist-gear no-print" aria-label="Recommended park gear">
        <AmazonProductModules slug="packing-checklist" />
      </section>

      <section className="checklist-ticket-cta no-print" aria-label="Discount Orlando tickets">
        <div>
          <h2>Still need Orlando park tickets?</h2>
          <p>
            Compare authorized discount Disney World, Universal Orlando, Epic Universe, SeaWorld,
            and LEGOLAND tickets before you pay gate prices.
          </p>
          <p className="checklist-disclosure">
            Ticket links may earn Plan Your Park a commission at no extra cost to you.{" "}
            <Link href="/affiliate-disclosure/">Affiliate disclosure</Link>.
          </p>
        </div>
        <div className="checklist-ticket-actions">
          <a
            href={AFFILIATE_LINKS.ucDealsPage}
            target="_blank"
            rel="sponsored noopener noreferrer"
            className="checklist-btn checklist-btn-primary"
          >
            Compare Discount Tickets →
          </a>
          <Link href="/deals/" className="checklist-btn checklist-btn-ghost">
            See All Ticket Deals
          </Link>
        </div>
      </section>

      <style>{`
        .checklist-page {
          max-width: 980px;
          margin: 0 auto;
          padding: 2rem 1.5rem 4rem;
        }
        .checklist-header {
          text-align: center;
          margin-bottom: 2rem;
        }
        .checklist-kicker {
          font-size: 0.85rem;
          font-weight: 700;
          letter-spacing: 0.06em;
          text-transform: uppercase;
          color: var(--primary);
          margin: 0 0 0.5rem;
        }
        .checklist-header h1 {
          font-family: var(--font-heading);
          font-size: clamp(1.75rem, 4.5vw, 2.4rem);
          font-weight: 800;
          color: var(--text-dark);
          margin: 0 0 0.75rem;
        }
        .checklist-subtitle {
          color: var(--text-medium);
          font-size: 1.05rem;
          max-width: 680px;
          margin: 0 auto 1.25rem;
          line-height: 1.6;
        }
        .checklist-actions {
          display: flex;
          flex-wrap: wrap;
          justify-content: center;
          gap: 0.75rem;
        }
        .checklist-btn {
          display: inline-flex;
          align-items: center;
          justify-content: center;
          padding: 0.75rem 1.25rem;
          border-radius: 10px;
          font-weight: 700;
          font-size: 0.95rem;
          text-decoration: none;
          cursor: pointer;
          border: none;
          transition: opacity 0.15s ease;
        }
        .checklist-btn-primary {
          background: var(--primary);
          color: #ffffff !important;
        }
        .checklist-btn-secondary {
          background: var(--text-dark);
          color: #ffffff !important;
        }
        .checklist-btn-ghost {
          background: var(--bg-white);
          color: var(--text-dark) !important;
          border: 1px solid var(--border);
        }
        .checklist-grid {
          display: grid;
          grid-template-columns: repeat(2, minmax(0, 1fr));
          gap: 1.25rem;
          margin-bottom: 2.5rem;
        }
        .checklist-card {
          background: var(--bg-white);
          border: 1px solid var(--border);
          border-radius: 14px;
          padding: 1.25rem 1.4rem;
        }
        .checklist-card h2 {
          font-family: var(--font-heading);
          font-size: 1.1rem;
          font-weight: 800;
          color: var(--text-dark);
          margin: 0 0 0.85rem;
          padding-bottom: 0.5rem;
          border-bottom: 2px solid var(--primary);
        }
        .checklist-card ul {
          list-style: none;
          padding: 0;
          margin: 0;
          display: flex;
          flex-direction: column;
          gap: 0.55rem;
        }
        .checklist-card li {
          display: flex;
          align-items: flex-start;
          gap: 0.6rem;
          color: var(--text-dark);
          font-size: 0.94rem;
          line-height: 1.45;
        }
        .checklist-box {
          flex: 0 0 15px;
          width: 15px;
          height: 15px;
          margin-top: 3px;
          border: 1.5px solid var(--text-medium);
          border-radius: 3px;
        }
        .checklist-gear {
          margin-bottom: 2.5rem;
        }
        .checklist-ticket-cta {
          background: var(--bg-light);
          border: 1px solid var(--border);
          border-radius: 16px;
          padding: 1.5rem 1.75rem;
          display: flex;
          flex-wrap: wrap;
          align-items: center;
          justify-content: space-between;
          gap: 1.25rem;
        }
        .checklist-ticket-cta h2 {
          font-family: var(--font-heading);
          font-size: 1.25rem;
          margin: 0 0 0.4rem;
          color: var(--text-dark);
        }
        .checklist-ticket-cta p {
          margin: 0;
          color: var(--text-medium);
          max-width: 540px;
          line-height: 1.55;
        }
        .checklist-disclosure {
          font-size: 0.82rem;
          margin-top: 0.5rem !important;
        }
        .checklist-ticket-actions {
          display: flex;
          flex-wrap: wrap;
          gap: 0.65rem;
        }
        @media (max-width: 720px) {
          .checklist-grid {
            grid-template-columns: 1fr;
          }
        }
        @media print {
          header.site-header,
          footer.site-footer,
          nav,
          .no-print {
            display: none !important;
          }
          .checklist-page {
            padding: 0;
            max-width: 100%;
          }
          .checklist-grid {
            grid-template-columns: repeat(2, 1fr);
            gap: 0.75rem;
          }
          .checklist-card {
            break-inside: avoid;
            padding: 0.75rem;
          }
        }
      `}</style>
    </div>
  );
}
