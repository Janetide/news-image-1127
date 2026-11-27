// main.ts — hand in the 27 November 2026 front page.
//
// The entry is a single bundled image. This program checks it is a whole,
// in-limits PNG and copies it to the output directory. It reads nothing
// from the network and writes the same bytes on every run.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const OUT = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const SRC = join(import.meta.dirname, "entry.png");

function fail(message: string): never {
  console.error(`main.ts: ${message}`);
  process.exit(1);
}

const data = readFileSync(SRC);
if (data.length < 8 || !data.subarray(0, 8).equals(
  Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]))) {
  fail("entry.png is not a PNG (bad magic bytes)");
}
if (data.length > 1048576) {
  fail(`entry.png is ${data.length} bytes, over the 1 MiB limit`);
}
// PNG header: width and height are big-endian uint32 at offsets 16 and 20.
const width = data.readUInt32BE(16);
const height = data.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  fail(`entry.png is ${width}x${height}, expected 1024x1024`);
}

mkdirSync(OUT, { recursive: true });
const dest = join(OUT, "entry.png");
copyFileSync(SRC, dest);
const written = statSync(dest).size;
if (written !== data.length) {
  fail(`copied ${written} bytes, expected ${data.length}`);
}
console.log(`main.ts: wrote ${dest} (${written} bytes, 1024x1024 PNG)`);
