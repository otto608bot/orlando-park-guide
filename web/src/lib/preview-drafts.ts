/**
 * Deploy-preview only. Do not merge this helper into main/production.
 *
 * Netlify deploy-preview builds overlay a snapshot of unpublished Sanity
 * drafts (checked in as preview-overlay-data.json) so Bennett can review
 * them without publishing. Live Sanity draft reads are not used here:
 * the site's Netlify token cannot use the drafts perspective.
 *
 * Other drafts stay hidden, including the parked
 * orlando-theme-parks-for-families and disney-vs-universal drafts.
 */
import overlay from "./preview-overlay-data.json";

type BlogOverlay = Record<string, unknown>;

const previewBlogs = (overlay as { blogs: Record<string, BlogOverlay> }).blogs;
const previewRides = (overlay as { rides: Array<Record<string, unknown>> }).rides;

export const PREVIEW_BLOG_SLUGS = Object.keys(previewBlogs);

export function isSanityDraftPreviewBuild(): boolean {
  return process.env.CONTEXT === "deploy-preview";
}

function publishedId(id: string): string {
  return id.startsWith("drafts.") ? id.slice("drafts.".length) : id;
}

function slugOf(value: unknown): string {
  if (typeof value === "string") return value;
  if (value && typeof value === "object" && "current" in value) {
    const current = (value as { current?: unknown }).current;
    return typeof current === "string" ? current : "";
  }
  return "";
}

function overlayRideList(rides: unknown): unknown {
  if (!Array.isArray(rides)) return rides;
  const byId = new Map(previewRides.map((ride) => [publishedId(String(ride._id)), ride]));
  return rides.map((ride) => {
    if (!ride || typeof ride !== "object" || !("_id" in ride)) return ride;
    const extra = byId.get(publishedId(String((ride as { _id: string })._id)));
    return extra ? { ...ride, ...extra, _id: publishedId(String(extra._id)) } : ride;
  });
}

export async function applyPreviewDrafts<T>(
  query: string,
  params: Record<string, unknown> | undefined,
  result: T,
): Promise<T> {
  if (!isSanityDraftPreviewBuild()) return result;

  const q = String(query);
  const slug = typeof params?.slug === "string" ? params.slug : "";

  if (slug && previewBlogs[slug] && q.includes("blogPost")) {
    return previewBlogs[slug] as T;
  }

  if (q.includes('_type == "ride"') || q.includes("_type == 'ride'")) {
    return overlayRideList(result) as T;
  }

  if (q.includes("blogPost") && Array.isArray(result)) {
    const items = result as unknown[];
    if (items.every((item) => typeof item === "string")) {
      const missing = PREVIEW_BLOG_SLUGS.filter((s) => !items.includes(s));
      return (missing.length ? [...missing, ...items] : items) as T;
    }

    const used = new Set<string>();
    const mapped = items.map((item) => {
      if (!item || typeof item !== "object") return item;
      const itemSlug = slugOf((item as { slug?: unknown }).slug);
      if (itemSlug && previewBlogs[itemSlug]) {
        used.add(itemSlug);
        return previewBlogs[itemSlug];
      }
      return item;
    });
    const missingDocs = PREVIEW_BLOG_SLUGS.filter((s) => !used.has(s)).map((s) => previewBlogs[s]);
    return (missingDocs.length ? [...missingDocs, ...mapped] : mapped) as T;
  }

  return result;
}
