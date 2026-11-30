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

export const PREVIEW_BLOG_SLUG = "how-many-rides-orlando-theme-parks";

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

const previewBlog = overlay.blog as Record<string, unknown>;
const previewRides = overlay.rides as Array<Record<string, unknown>>;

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

  if (slug === PREVIEW_BLOG_SLUG && q.includes("blogPost")) {
    return previewBlog as T;
  }

  if (q.includes('_type == "ride"') || q.includes("_type == 'ride'")) {
    return overlayRideList(result) as T;
  }

  if (q.includes("blogPost") && Array.isArray(result)) {
    const hasSlug = (result as unknown[]).some((item) => {
      if (typeof item === "string") return item === PREVIEW_BLOG_SLUG;
      if (item && typeof item === "object") {
        return slugOf((item as { slug?: unknown }).slug) === PREVIEW_BLOG_SLUG;
      }
      return false;
    });
    if (!hasSlug) {
      if ((result as unknown[]).every((item) => typeof item === "string")) {
        return [PREVIEW_BLOG_SLUG, ...(result as unknown as string[])] as T;
      }
      return [previewBlog, ...(result as unknown as object[])] as T;
    }
  }

  return result;
}
