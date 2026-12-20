import type { Metadata } from "next";
export const revalidate = 60;
import Link from "next/link";
import { sanityClient } from "@/lib/sanity";
import RidesClient from "./RidesClient";
import { createPageMetadata, getRidesHubJsonLd } from "@/lib/seo";
import { RIDE_HEIGHT_PRESETS } from "@/lib/ride-presets";
import TripPlanningBanner from "@/components/TripPlanningBanner";
import { AFFILIATE_LINKS } from "@/config/affiliate-links";

export const metadata: Metadata = createPageMetadata({
  title: "Orlando Ride Height Finder (2026–2027): Filter 150+ Disney & Universal Rides",
  description:
    "Enter your child's height once to see every ride they can ride at Disney World, Universal, Epic Universe, SeaWorld & LEGOLAND. Shareable height lists for families.",
  path: "/rides",
  keywords: [
    "orlando rides by height",
    "theme park height requirements kids",
    "which rides can my kid ride orlando",
    "disney height filter",
    "universal height filter",
    "rides under 40 inches",
    "epic universe rides by height",
  ],
});

async function getAllRides() {
  return sanityClient.fetch(`
    *[_type == "ride"] | order(park asc, thrillLevel desc, name asc) {
      _id,
      name,
      park,
      slug,
      description,
      heightRequirement,
      thrillLevel,
      rideType,
      accessibility,
      image { asset-> { url }, alt },
      isClosed,
      closureNote
    }
  `);
}

export default async function RidesPage() {
  const rides = await getAllRides();
  const ridesJsonLd = getRidesHubJsonLd(
    RIDE_HEIGHT_PRESETS.map((p) => ({
      href: p.seoPath,
      label: p.label,
      blurb: p.blurb,
    })),
    rides.length,
  );

  return (
    <div className="rides-page-wrapper">
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(ridesJsonLd) }}
      />
      <header className="rides-header">
        <h1>Orlando Ride Finder — Filter by Your Kid&apos;s Height</h1>
        <p className="rides-subtitle">
          {rides.length} rides across Disney World, Universal Orlando (including Epic Universe),
          SeaWorld, and LEGOLAND. Set height once, then see what your kids can actually ride —
          share the filtered link with your group.
        </p>
      </header>

      <section className="rides-seo-panel" aria-label="Quick height filters">
        <h2>Quick height presets (shareable)</h2>
        <p className="rides-seo-lead">
          Open a crawlable height list (static ride names + unique SEO page), or jump straight into
          the interactive finder with filters applied so you can text the link to a co-planner.
        </p>
        <ul className="rides-preset-grid">
          {RIDE_HEIGHT_PRESETS.map((preset) => (
            <li key={preset.slug}>
              <Link href={preset.seoPath} className="rides-preset-card">
                <span className="rides-preset-label">{preset.label}</span>
                <span className="rides-preset-blurb">{preset.blurb}</span>
              </Link>
            </li>
          ))}
        </ul>
        <p className="rides-seo-lead rides-interactive-links">
          Prefer the live filter UI? Jump in with filters applied:{" "}
          <Link href="/rides/?height=40">under ~40&quot;</Link>
          {", "}
          <Link href="/rides/?height=40&parks=Magic%20Kingdom">MK under 40&quot;</Link>
          {", "}
          <Link href="/rides/?height=40&parks=Universal%20Studios%20Florida">
            USF under 40&quot;
          </Link>
          {", "}
          <Link href="/rides/?height=40&parks=Epic%20Universe">Epic under 40&quot;</Link>
          {", or "}
          <Link href="/rides/?height=40&parks=Magic%20Kingdom&calm=true">MK calm + under 40&quot;</Link>
          .
        </p>
        <p className="rides-guide-links">
          Prefer a guided list? See{" "}
          <Link href="/blog/best-magic-kingdom-rides-kids-under-40-inches/">
            Magic Kingdom rides under 40 inches
          </Link>
          ,{" "}
          <Link href="/blog/universal-orlando-height-requirements/">
            Universal height requirements
          </Link>
          , or our{" "}
          <Link href="/blog/epic-universe-rides-ranked-guide/">Epic Universe rides ranked</Link>{" "}
          guide. Comparing parks first? Start at the{" "}
          <Link href="/parks/">Orlando parks hub</Link>
          . Ready to book?{" "}
          <Link href="/deals/">Compare family ticket deals</Link>.
        </p>
      </section>

      <section className="rides-seo-panel rides-faq" aria-label="Ride finder FAQ">
        <h2>Ride finder FAQ</h2>
        <h3>How do I filter Orlando rides by my child&apos;s height?</h3>
        <p className="rides-seo-lead">
          Set your child&apos;s height (for example ~40 inches) in the finder, or tap a shareable
          preset above. Add a park filter when you already know which park day you are building so
          your group only sees rides that kid can board.
        </p>
        <h3>Which height presets should families start with?</h3>
        <p className="rides-seo-lead">
          Start with under ~40 inches for preschoolers, then 44 inches and 48 inches as thrills
          unlock, and 52 inches+ when near-full park access matters. Multi-park presets (Disney World
          all four parks, Universal Orlando USF + Islands + Epic) help when the resort is locked but
          the park day isn&apos;t: try{" "}
          <Link href="/rides/for/disney-world-44/">Disney World at 44 inches</Link>,{" "}
          <Link href="/rides/for/universal-orlando-44/">Universal Orlando at 44 inches</Link>, a{" "}
          <Link href="/rides/for/disney-world-calm-under-40/">calmer Disney World short-rider list</Link>
          , or near-full access at{" "}
          <Link href="/rides/for/disney-world-52/">Disney World 52 inches+</Link> /{" "}
          <Link href="/rides/for/universal-orlando-52/">Universal Orlando 52 inches+</Link>.
          Single-park presets (Magic
          Kingdom, Hollywood Studios, Epic Universe, Islands of Adventure, SeaWorld, LEGOLAND) help when
          the park day is already locked — including park-level 52&quot;+ lists like{" "}
          <Link href="/rides/for/magic-kingdom-52/">Magic Kingdom 52 inches+</Link>,{" "}
          <Link href="/rides/for/epic-universe-52/">Epic Universe 52 inches+</Link>,{" "}
          <Link href="/rides/for/seaworld-52/">SeaWorld 52 inches+</Link>, and{" "}
          <Link href="/rides/for/legoland-52/">LEGOLAND 52 inches+</Link>.
        </p>
        <h3>Do height filters replace official park rules?</h3>
        <p className="rides-seo-lead">
          No. Filters help you plan from published height bands, but cast members enforce the
          park&apos;s current posted requirements at the ride. Recheck official signs on trip day,
          especially for new or refurbished attractions.
        </p>
      </section>

      <RidesClient rides={rides} />

      <TripPlanningBanner
        amazonSlug="rides"
        ticketHref={AFFILIATE_LINKS.ucDealsPage}
        ticketHeading="Ready to book your park days? Save on Orlando tickets"
        ticketCopy="Once you know which parks fit your kids' heights, compare authorized discount Disney World, Universal Orlando, Epic Universe, SeaWorld & LEGOLAND tickets."
        ticketCtaText="Compare Discount Tickets →"
        emailSource="rides"
      />

      <style>{`
        .rides-page-wrapper {
          max-width: 1400px;
          margin: 0 auto;
        }

        .rides-header {
          text-align: center;
          padding: 2rem 1.5rem 0.75rem;
        }

        .rides-header h1 {
          font-family: var(--font-heading);
          font-size: clamp(1.75rem, 5vw, 2.5rem);
          font-weight: 800;
          color: var(--text-dark);
          margin-bottom: 1rem;
        }

        .rides-subtitle {
          font-size: 1.0625rem;
          color: var(--text-medium);
          max-width: 720px;
          margin: 0 auto;
          line-height: 1.65;
        }

        .rides-seo-panel {
          max-width: 1200px;
          margin: 0 auto 0.5rem;
          padding: 0 1.5rem 0.5rem;
        }

        .rides-seo-panel h2 {
          font-family: var(--font-heading);
          font-size: 1.25rem;
          font-weight: 800;
          color: var(--text-dark);
          margin: 0 0 0.5rem;
        }

        .rides-seo-lead {
          color: var(--text-medium);
          font-size: 0.98rem;
          line-height: 1.6;
          margin: 0 0 1rem;
          max-width: 760px;
        }

        .rides-preset-grid {
          list-style: none;
          margin: 0 0 1rem;
          padding: 0;
          display: grid;
          grid-template-columns: repeat(3, minmax(0, 1fr));
          gap: 0.75rem;
        }

        .rides-preset-card {
          display: flex;
          flex-direction: column;
          gap: 0.25rem;
          text-decoration: none;
          border: 1px solid var(--border);
          background: var(--bg-light, #fff7ed);
          border-radius: 12px;
          padding: 0.85rem 1rem;
          transition: border-color 0.15s ease, box-shadow 0.15s ease;
        }

        .rides-preset-card:hover {
          border-color: var(--primary);
          box-shadow: 0 4px 14px rgba(0, 0, 0, 0.06);
        }

        .rides-preset-label {
          font-weight: 800;
          color: var(--text-dark);
          font-size: 1rem;
        }

        .rides-preset-blurb {
          font-size: 0.875rem;
          color: var(--text-medium);
          line-height: 1.4;
        }

        .rides-guide-links {
          color: var(--text-medium);
          font-size: 0.95rem;
          line-height: 1.65;
          margin: 0 0 0.5rem;
          max-width: 860px;
        }

        .rides-guide-links a {
          color: var(--primary);
          font-weight: 600;
        }

        .rides-faq h3 {
          font-family: var(--font-heading);
          font-size: 1.05rem;
          font-weight: 700;
          color: var(--text-dark);
          margin: 1rem 0 0.35rem;
        }

        .rides-faq h3:first-of-type {
          margin-top: 0.25rem;
        }

        @media (max-width: 900px) {
          .rides-preset-grid {
            grid-template-columns: repeat(2, minmax(0, 1fr));
          }
        }

        @media (max-width: 520px) {
          .rides-preset-grid {
            grid-template-columns: 1fr;
          }
          .rides-seo-panel {
            padding: 0 1rem 0.25rem;
          }
        }
      `}</style>
    </div>
  );
}
