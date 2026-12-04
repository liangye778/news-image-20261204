// Entry: copy the pre-rendered 4 December 2026 world-news image to /output.
// The image is drawn offline by draw.py (PIL, DejaVu/Liberation) and committed
// as entry.png (1024x1024, under 1 MiB); this program only validates the PNG
// signature and size, then copies it, so two runs write identical bytes.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const source = join(here, "entry.png");
const bytes = readFileSync(source);
const PNG_SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (
  bytes.length < 8 ||
  !PNG_SIGNATURE.every((b, i) => bytes[i] === b) ||
  bytes.length >= 1024 * 1024
) {
  throw new Error("entry.png is not a PNG under 1 MiB");
}
mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));
console.log(`wrote entry.png (${bytes.length} bytes)`);
