'use client';

import { useEffect } from 'react';

type Gtag = (...args: unknown[]) => void;

declare global {
  interface Window {
    dataLayer?: unknown[];
    gtag?: Gtag;
  }
}

const AMAZON_DOMAINS = ['amazon.com', 'amzn.to'];
const TICKET_AFFILIATE_DOMAINS = [
  'undercovertourist',
  'dpbolvw.net',
  'tkqlhce.com',
  'anrdoezrs.net',
  'kqzyfj.com',
  'jdoqocy.com',
];
const MARKETPLACE_DOMAINS = ['viator.com', 'babyquip.com', 'stay22.com'];

function matchesAny(href: string, domains: string[]): boolean {
  const lower = href.toLowerCase();
  return domains.some((domain) => lower.includes(domain));
}

function destinationType(href: string): string {
  if (matchesAny(href, AMAZON_DOMAINS)) return 'amazon';
  if (matchesAny(href, TICKET_AFFILIATE_DOMAINS)) return 'tickets';
  if (matchesAny(href, MARKETPLACE_DOMAINS)) return 'marketplace';
  return 'sponsored_external';
}

export default function AffiliateClickTracker() {
  useEffect(() => {
    function onClick(event: MouseEvent) {
      const target = event.target;
      if (!(target instanceof Element)) return;
      const link = target.closest<HTMLAnchorElement>('a[href]');
      if (!link) return;

      const href = link.href;
      const isAffiliate =
        link.rel.includes('sponsored') ||
        matchesAny(href, AMAZON_DOMAINS) ||
        matchesAny(href, TICKET_AFFILIATE_DOMAINS) ||
        matchesAny(href, MARKETPLACE_DOMAINS);

      if (!isAffiliate || !window.gtag) return;

      window.gtag('event', 'affiliate_click', {
        page_path: window.location.pathname,
        destination_type: destinationType(href),
        link_text: (link.textContent || '').trim().slice(0, 120),
        link_url: href,
        amazon_tag: link.dataset.amazonTag || undefined,
      });
    }

    document.addEventListener('click', onClick, true);
    return () => document.removeEventListener('click', onClick, true);
  }, []);

  return null;
}
