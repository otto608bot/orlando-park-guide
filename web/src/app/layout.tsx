import type { Metadata } from "next";
import { Inter, Nunito } from "next/font/google";
import Script from "next/script";
import "./globals.css";
import "./blog.css";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import AffiliateClickTracker from "@/components/AffiliateClickTracker";
import { FiltersProvider } from "@/context/FiltersContext";
import { Suspense } from "react";
import { SITE_NAME, SITE_URL, getSiteJsonLd } from "@/lib/seo";

const inter = Inter({ subsets: ["latin"], variable: "--font-inter" });
const nunito = Nunito({ subsets: ["latin"], variable: "--font-nunito", weight: ["400", "600", "700", "800"] });

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: {
    default: `${SITE_NAME} | Orlando Theme Park Planning Guide`,
    template: `%s | ${SITE_NAME}`,
  },
  description:
    "Plan Orlando theme parks with kids: filter Disney, Universal, Epic Universe, SeaWorld & LEGOLAND rides by height and thrill — then pick the right park.",
  keywords: [
    "Orlando theme parks with kids",
    "Disney World",
    "Universal Orlando",
    "rides by height",
    "Epic Universe",
    "theme park planning",
  ],
  openGraph: {
    siteName: SITE_NAME,
    type: "website",
    locale: "en_US",
  },
  icons: {
    icon: [
      { url: '/favicon-32x32.png', sizes: '32x32' },
      { url: '/favicon-64x64.png', sizes: '64x64' },
    ],
    apple: '/favicon-180x180.png',
  },
  ...(process.env.CONTEXT === "deploy-preview"
    ? { robots: { index: false, follow: false } }
    : {}),
};

const siteJsonLd = getSiteJsonLd();

function FiltersLoader() {
  return (
    <div style={{ display: 'flex', gap: '2rem', maxWidth: '1400px', margin: '0 auto', padding: '2rem 1.5rem' }}>
      <div style={{ width: '280px', height: '400px', background: 'var(--bg-light)', borderRadius: '12px' }} />
      <div style={{ flex: 1 }}>
        <div style={{ height: '200px', background: 'var(--bg-light)', borderRadius: '12px', marginBottom: '1rem' }} />
        <div style={{ height: '100px', background: 'var(--bg-light)', borderRadius: '12px' }} />
      </div>
    </div>
  );
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={`${inter.variable} ${nunito.variable}`}>
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Nunito:wght@400;600;700;800&display=swap" rel="stylesheet" />
      </head>
      <body>
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(siteJsonLd) }}
        />
        <Suspense fallback={<FiltersLoader />}>
          <FiltersProvider>
            {process.env.CONTEXT === "deploy-preview" && (
              <div
                role="status"
                style={{
                  background: "#134e4a",
                  color: "#fff",
                  textAlign: "center",
                  padding: "0.6rem 1rem",
                  fontSize: "0.95rem",
                }}
              >
                Draft preview only — not live on planyourpark.com. Unpublished draft posts and a few ride-finder updates are visible here so they can be reviewed.
              </div>
            )}
            <Header />
            <main className="main-content">
              {children}
            </main>
            <Footer />
          </FiltersProvider>
        </Suspense>
        <AffiliateClickTracker />

        {/* Google Analytics */}
        <Script
          src="https://www.googletagmanager.com/gtag/js?id=G-SJHPEWNBLS"
          strategy="afterInteractive"
        />
        <Script id="google-analytics" strategy="afterInteractive">
          {`
            window.dataLayer = window.dataLayer || [];
            function gtag(){dataLayer.push(arguments);}
            gtag('js', new Date());
            gtag('config', 'G-SJHPEWNBLS');
          `}
        </Script>
      </body>
    </html>
  );
}
