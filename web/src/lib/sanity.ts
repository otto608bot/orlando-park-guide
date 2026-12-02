import { createClient } from '@sanity/client';
import { applyPreviewDrafts } from './preview-drafts';

// rebuild-stamp: 2026-09-25-parks-mobile-disney-vs-universal

const projectId = process.env.NEXT_PUBLIC_SANITY_PROJECT_ID || 'hd7qwtcq';
const dataset = process.env.NEXT_PUBLIC_SANITY_DATASET || 'production';

// Static export builds should not use the Sanity CDN — CDN can lag behind
// mutations and bake stale bodies into Netlify HTML.
const publishedClient = createClient({
  projectId,
  dataset,
  apiVersion: '2024-01-01',
  useCdn: false,
});

/** Published content in production; allowlisted drafts on Netlify deploy previews only. */
export const sanityClient = {
  fetch: async <T = any>(query: string, params?: Record<string, unknown>): Promise<T> => {
    const result = params
      ? await publishedClient.fetch<T>(query, params as any)
      : await publishedClient.fetch<T>(query);
    return applyPreviewDrafts(query, params, result);
  },
};

// Server-side client with token for write operations
export const sanityWriteClient = createClient({
  projectId,
  dataset,
  apiVersion: '2024-01-01',
  useCdn: false,
  token: process.env.SANITY_API_TOKEN,
});
