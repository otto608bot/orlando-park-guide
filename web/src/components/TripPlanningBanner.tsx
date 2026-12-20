import Link from "next/link";
import { AmazonProductModules } from "@/components/AmazonProductModule";
import NewsletterForm from "@/components/NewsletterForm";

interface TripPlanningBannerProps {
  amazonSlug: string;
  ticketHref?: string;
  ticketHeading?: string;
  ticketCopy?: string;
  ticketCtaText?: string;
  emailSource: string;
  showTicketCta?: boolean;
}

export default function TripPlanningBanner({
  amazonSlug,
  ticketHref,
  ticketHeading = "Save on Orlando Theme Park Tickets",
  ticketCopy = "Compare authorized discount tickets for Disney World, Universal Orlando, Epic Universe, SeaWorld, and LEGOLAND before paying gate prices.",
  ticketCtaText = "Compare Discount Tickets →",
  emailSource,
  showTicketCta = true,
}: TripPlanningBannerProps) {
  return (
    <section className="tpb-wrap" aria-label="Trip planning essentials">
      {showTicketCta && ticketHref ? (
        <div className="tpb-ticket">
          <div className="tpb-ticket-copy">
            <p className="tpb-kicker">Authorized Ticket Savings</p>
            <h2>{ticketHeading}</h2>
            <p>{ticketCopy}</p>
            <p className="tpb-disclosure">
              Ticket links may earn Plan Your Park a commission at no extra cost to you.{" "}
              <Link href="/affiliate-disclosure/">Affiliate disclosure</Link>.
            </p>
          </div>
          <div className="tpb-ticket-actions">
            <a
              href={ticketHref}
              target="_blank"
              rel="sponsored noopener noreferrer"
              className="tpb-btn-primary"
            >
              {ticketCtaText}
            </a>
            <Link href="/deals/" className="tpb-btn-secondary">
              All Ticket Deals
            </Link>
          </div>
        </div>
      ) : null}

      <div className="tpb-gear">
        <AmazonProductModules slug={amazonSlug} />
      </div>

      <div className="blog-email-capture tpb-email">
        <h3>Get Our Free Printable Orlando Park Packing Checklist</h3>
        <p>
          Instant 1-page PDF checklist for Disney World, Universal &amp; Epic Universe — plus
          weekly ticket deals and height-requirement updates.
        </p>
        <NewsletterForm source={emailSource} />
      </div>

      <style>{`
        .tpb-wrap {
          margin-top: 2.5rem;
          display: flex;
          flex-direction: column;
          gap: 1.75rem;
        }
        .tpb-ticket {
          background: var(--bg-light, #f8fafc);
          border: 1px solid var(--border, #e2e8f0);
          border-radius: 16px;
          padding: 1.5rem 1.75rem;
          display: flex;
          flex-wrap: wrap;
          align-items: center;
          justify-content: space-between;
          gap: 1.25rem;
        }
        .tpb-kicker {
          font-size: 0.78rem;
          font-weight: 700;
          letter-spacing: 0.06em;
          text-transform: uppercase;
          color: var(--primary, #f37021);
          margin: 0 0 0.35rem;
        }
        .tpb-ticket-copy {
          flex: 1 1 320px;
        }
        .tpb-ticket-copy h2 {
          font-family: var(--font-heading);
          font-size: 1.3rem;
          font-weight: 800;
          color: var(--text-dark, #0f172a);
          margin: 0 0 0.45rem;
        }
        .tpb-ticket-copy p {
          margin: 0;
          color: var(--text-medium, #475569);
          line-height: 1.55;
        }
        .tpb-disclosure {
          font-size: 0.82rem;
          margin-top: 0.55rem !important;
        }
        .tpb-disclosure a {
          color: var(--primary, #f37021);
          text-decoration: underline;
        }
        .tpb-ticket-actions {
          display: flex;
          flex-wrap: wrap;
          gap: 0.65rem;
        }
        .tpb-btn-primary {
          display: inline-block;
          background: var(--primary, #f37021);
          color: #ffffff !important;
          text-decoration: none;
          font-weight: 700;
          padding: 0.75rem 1.25rem;
          border-radius: 10px;
        }
        .tpb-btn-secondary {
          display: inline-block;
          background: var(--bg-white, #ffffff);
          color: var(--primary, #f37021) !important;
          border: 2px solid var(--primary, #f37021);
          text-decoration: none;
          font-weight: 700;
          padding: 0.7rem 1.1rem;
          border-radius: 10px;
        }
        .tpb-email {
          margin-top: 0 !important;
        }
      `}</style>
    </section>
  );
}
