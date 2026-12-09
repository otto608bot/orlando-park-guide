/**
 * Regenerates the RIDE_IMAGE_SLUGS set in src/lib/ride-images.ts
 * from files in public/images/rides. Run after adding or removing ride photos:
 *   node scripts/generate-ride-image-manifest.mjs
 */
import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const ridesDir = join(root, "public/images/rides");
const target = join(root, "src/lib/ride-images.ts");
const exts = new Set([".jpg", ".jpeg", ".png", ".webp"]);

const slugs = readdirSync(ridesDir, { withFileTypes: true })
  .filter((e) => e.isFile() && exts.has(e.name.slice(e.name.lastIndexOf(".")).toLowerCase()))
  .map((e) => e.name.replace(/\.[^.]+$/, ""))
  .sort();

const body = slugs.map((s) => `  "${s}"`).join(",\n");
const src = readFileSync(target, "utf8");
const next = src.replace(
  /export const RIDE_IMAGE_SLUGS: ReadonlySet<string> = new Set\(\[[\s\S]*?\]\);/,
  `export const RIDE_IMAGE_SLUGS: ReadonlySet<string> = new Set([\n${body},\n]);`,
);
if (next === src) {
  console.error("Could not find RIDE_IMAGE_SLUGS in", target);
  process.exit(1);
}
writeFileSync(target, next);
console.log(`Wrote ${slugs.length} slugs to src/lib/ride-images.ts`);
