// main.ts - copy-only entry for news-image-20261203.
// Reads the committed entry.png, validates it, and writes the same bytes
// to OUTPUT_DIR. It never regenerates the image at grade time.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
let srcPath = join(here, "entry.png");
try {
  readFileSync(srcPath);
} catch {
  srcPath = join(process.cwd(), "entry.png");
}
const outDir = process.env.OUTPUT_DIR;
if (!outDir) {
  throw new Error("OUTPUT_DIR is not set");
}

const bytes = readFileSync(srcPath);

// Kit limit: the whole image file must be at most 1 MiB.
if (bytes.length > 1024 * 1024) {
  throw new Error(`entry.png: ${bytes.length} bytes exceeds the 1 MiB limit`);
}

// PNG signature: 89 50 4E 47 0D 0A 1A 0A
const SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (bytes.length < 33 || SIG.some((b, i) => bytes[i] !== b)) {
  throw new Error("entry.png: bad PNG signature");
}

// IHDR chunk starts at byte 8: length(4) + "IHDR" + width(4) + height(4)
if (bytes.toString("ascii", 12, 16) !== "IHDR") {
  throw new Error("entry.png: missing IHDR chunk");
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png: expected 1024x1024, got ${width}x${height}`);
}

// The final 12 bytes must be the empty IEND chunk.
if (bytes.toString("ascii", bytes.length - 8, bytes.length - 4) !== "IEND") {
  throw new Error("entry.png: missing IEND chunk (truncated file?)");
}

mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, "entry.png"), bytes);
