/**
 * Deploy-preview only. Do not merge this helper into main/production.
 *
 * When Netlify CONTEXT is deploy-preview and SANITY_API_TOKEN is present,
 * overlay a short allowlist of unpublished Sanity drafts so Bennett can
 * review them on a free deploy preview. Other drafts (including the parked
 * orlando-theme-parks-for-families and disney-vs-universal drafts) stay hidden.
 */
import { createClient } from "@sanity/client";

export const PREVIEW_BLOG_SLUG = "how-many-rides-orlando-theme-parks";
export const PREVIEW_BLOG_DRAFT_ID = "drafts.blogPost-how-many-rides-orlando-theme-parks";
export const PREVIEW_RIDE_IDS = [
  "ride-legoland-kid-power-towers",
  "ride-legoland-duplo-tractor",
  "UzjbPEJ4gI65TQn8dT7z98", // Antarctica: Empire of the Penguin
] as const;

export function isSanityDraftPreviewBuild(): boolean {
  return (
    process.env.CONTEXT === "deploy-preview" &&
    Boolean(process.env.SANITY_API_TOKEN)
  );
}

function previewClient() {
  return createClient({
    projectId: process.env.NEXT_PUBLIC_SANITY_PROJECT_ID || "hd7qwtcq",
    dataset: process.env.NEXT_PUBLIC_SANITY_DATASET || "production",
    apiVersion: "2024-01-01",
    useCdn: false,
    token: process.env.SANITY_API_TOKEN,
    perspective: "previewDrafts",
  });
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

async function fetchPreviewRides(): Promise<Array<Record<string, unknown>>> {
  return previewClient().fetch(
    `*[_id in $ids]{
      _id,
      name,
      "slug": slug.current,
      park,
      land,
      rideType,
      thrillLevel,
      heightRequirement,
      heightNotes,
      duration,
      rideDuration,
      description,
      image,
      accessibility,
      isClosed,
      closureNote,
      closedNote
    }`,
    { ids: PREVIEW_RIDE_IDS.slice() },
  );
}

function overlayRideList(rides: unknown, drafts: Array<Record<string, unknown>>): unknown {
  if (!Array.isArray(rides)) return rides;
  const byId = new Map(drafts.map((ride) => [publishedId(String(ride._id)), ride]));
  return rides.map((ride) => {
    if (!ride || typeof ride !== "object" || !("_id" in ride)) return ride;
    const overlay = byId.get(publishedId(String((ride as { _id: string })._id)));
    return overlay ? { ...ride, ...overlay, _id: publishedId(String(overlay._id)) } : ride;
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
    const draft = await previewClient().fetch(q, params);
    if (draft && typeof draft === "object") {
      const doc = draft as Record<string, unknown>;
      if (!doc.publishedAt) {
        return { ...doc, publishedAt: "2026-11-30T15:00:00Z" } as T;
      }
      return draft as T;
    }
  }

  if (q.includes('_type == "ride"') || q.includes("_type == 'ride'")) {
    const drafts = await fetchPreviewRides();
    return overlayRideList(result, drafts) as T;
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
      const projection =
        `{
          _id, title, slug, excerpt, heroImage { asset->{url}, alt }, alt,
          author, categories[]{ title, slug }, tags, publishedAt, readTime, body
        }`;
      const draft = await previewClient().fetch(
        `*[_id == $id][0]${projection}`,
        { id: PREVIEW_BLOG_DRAFT_ID },
      );
      if (draft) {
        const doc = {
          ...draft,
          publishedAt: draft.publishedAt || "2026-11-30T15:00:00Z",
        };
        return [doc, ...(result as unknown as object[])] as T;
      }
    }
  }

  return result;
}
