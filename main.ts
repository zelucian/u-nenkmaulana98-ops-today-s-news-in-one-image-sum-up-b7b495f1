// Entry program: writes the bundled front page to the output directory.
//
// The page is a fixed, pre-rendered PNG (entry.png) shipped in this
// repository. This program copies it to $MAKEFUN_OUTPUT_DIR/entry.png
// (or /output/entry.png) and validates the gate caps before exiting:
// PNG magic, width and height at most 1024, size at most 1 MiB.
// No network, no clock, no randomness: two runs write identical bytes.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1_048_576;
const MAX_DIM = 1024;

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const dest = join(outDir, "entry.png");

function fail(message: string): never {
  console.error(`entry: ${message}`);
  process.exit(1);
}

function pngDimensions(buf: Buffer): { width: number; height: number } {
  const magic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  if (buf.length < 33 || !buf.subarray(0, 8).equals(magic)) {
    fail("entry.png is not a PNG file");
  }
  if (buf.toString("ascii", 12, 16) !== "IHDR") {
    fail("entry.png has no IHDR chunk");
  }
  return {
    width: buf.readUInt32BE(16),
    height: buf.readUInt32BE(20),
  };
}

let data: Buffer;
try {
  data = readFileSync(src);
} catch {
  fail(`bundled entry.png not found at ${src}`);
}
const { width, height } = pngDimensions(data);
if (width > MAX_DIM || height > MAX_DIM) {
  fail(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
}
if (data.length > MAX_BYTES) {
  fail(`entry.png is ${data.length} bytes, over the 1 MiB cap`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dest);

// Re-read what was written and confirm it is byte-identical.
const written = readFileSync(dest);
if (!written.equals(data)) {
  fail("written entry.png differs from the bundled image");
}
const size = statSync(dest).size;
console.log(`entry: wrote ${dest} (${width}x${height}, ${size} bytes)`);
