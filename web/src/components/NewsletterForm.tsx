"use client";

import { useState, FormEvent } from "react";
import Link from "next/link";

const WEB3FORMS_KEY = "a0154d11-0e66-4a41-9699-43ca89848c3c";
const KIT_FORM_ID = process.env.NEXT_PUBLIC_KIT_FORM_ID?.trim() || "";

interface NewsletterFormProps {
  buttonText?: string;
  source?: string;
}

export default function NewsletterForm({
  buttonText = "Get Free Checklist",
  source = "site",
}: NewsletterFormProps) {
  const [status, setStatus] = useState<'idle' | 'loading' | 'success' | 'error'>('idle');
  const [email, setEmail] = useState('');
  const [errorMessage, setErrorMessage] = useState('');

  async function handleSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setStatus('loading');
    setErrorMessage('');

    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 10000);

    try {
      const provider = KIT_FORM_ID ? 'kit' : 'web3forms';
      let response: Response;

      if (KIT_FORM_ID) {
        const formData = new FormData();
        formData.append('email_address', email);
        response = await fetch(`https://app.kit.com/forms/${KIT_FORM_ID}/subscriptions`, {
          method: 'POST',
          body: formData,
          headers: { Accept: 'application/json' },
          signal: controller.signal,
        });
      } else {
        const formData = new FormData();
        formData.append('access_key', WEB3FORMS_KEY);
        formData.append('email', email);
        formData.append('subject', `New PYP Packing Checklist Signup (${source})`);
        formData.append('form_name', 'newsletter_packing_checklist');
        formData.append('source', source);

        response = await fetch('https://api.web3forms.com/submit', {
          method: 'POST',
          body: formData,
          signal: controller.signal,
        });
      }

      clearTimeout(timeoutId);

      if (response.ok) {
        setStatus('success');
        setEmail('');
        if (typeof window !== 'undefined' && typeof window.gtag === 'function') {
          window.gtag('event', 'newsletter_signup', {
            source,
            provider,
            page_path: window.location.pathname,
          });
        }
      } else {
        const data = await response.json().catch(() => ({}));
        setErrorMessage(data.message || 'Something went wrong. Please try again.');
        setStatus('error');
      }
    } catch (err: unknown) {
      clearTimeout(timeoutId);
      if (err instanceof Error && err.name === 'AbortError') {
        setErrorMessage('Request timed out. Please check your connection and try again.');
      } else {
        setErrorMessage('Network error. Please check your connection and try again.');
      }
      setStatus('error');
    }
  }

  if (status === 'success') {
    return (
      <div className="form-success">
        <p><strong>You&apos;re in!</strong> Your Printable Orlando Park Packing Checklist is ready:</p>
        <p style={{ marginTop: '0.75rem', display: 'flex', flexWrap: 'wrap', gap: '0.75rem', justifyContent: 'center' }}>
          <a
            href="/downloads/planyourpark-packing-checklist.pdf"
            download="PlanYourPark-Orlando-Packing-Checklist.pdf"
            style={{
              display: 'inline-block',
              padding: '0.6rem 1.1rem',
              borderRadius: '8px',
              background: '#f37021',
              color: '#ffffff',
              fontWeight: 700,
              textDecoration: 'none',
            }}
          >
            Download Printable PDF →
          </a>
          <Link
            href="/packing-checklist/"
            style={{
              display: 'inline-block',
              padding: '0.6rem 1.1rem',
              borderRadius: '8px',
              border: '1px solid currentColor',
              fontWeight: 600,
              textDecoration: 'none',
            }}
          >
            Open Print-Friendly Page
          </Link>
        </p>
      </div>
    );
  }

  return (
    <form onSubmit={handleSubmit} className="email-form" data-newsletter-source={source}>
      <input
        type="email"
        name="email"
        aria-label="Email address"
        placeholder="your@email.com"
        required
        value={email}
        onChange={(e) => setEmail(e.target.value)}
        disabled={status === 'loading'}
      />
      <button type="submit" disabled={status === 'loading'}>
        {status === 'loading' ? 'Sending...' : buttonText}
      </button>
      {status === 'error' && errorMessage && (
        <p className="form-error">{errorMessage}</p>
      )}
    </form>
  );
}
