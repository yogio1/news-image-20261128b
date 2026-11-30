// Entry program for make.fun's news-image-20261128 competition.
//
// The artwork is entry.png next to this file: a 1024x1024 PNG that sums up
// Saturday 28 November 2026's world news, rendered deterministically by
// entry-src.py (Pillow). This program re-checks the file against the rules —
// PNG magic bytes, IHDR size 1024x1024, at most 1 MiB, and a full chunk walk
// ending exactly at IEND — then places it in the output directory.
//
// Run: mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, copyFileSync, statSync, openSync, readSync, closeSync } from 'node:fs';
import { join } from 'node:path';

const PNG_MAGIC = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
const MAX_BYTES = 1048576;

const repo = process.env.MAKEFUN_BOT_DIR ?? new URL('.', import.meta.url).pathname;
const target = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const file = join(repo, 'entry.png');

function head(n, at = 0) {
  const buf = Buffer.alloc(n);
  const fd = openSync(file, 'r');
  try {
    if (readSync(fd, buf, 0, n, at) !== n) throw new Error(`${file}: shorter than ${at + n} bytes`);
  } finally {
    closeSync(fd);
  }
  return buf;
}

// 1. PNG or JPEG told apart by its first bytes — we ship a PNG.
const magic = head(8);
if (!magic.equals(PNG_MAGIC)) throw new Error(`${file}: not a PNG (bad magic bytes)`);

// 2. At most 1 MiB.
const bytes = statSync(file).size;
if (bytes > MAX_BYTES) throw new Error(`${file}: ${bytes} bytes exceeds the ${MAX_BYTES} cap`);

// 3. Dimensions, read from IHDR (starts at byte 16: 8-byte signature + chunk header).
const dims = head(8, 16);
const w = dims.readUInt32BE(0), h = dims.readUInt32BE(4);
if (w !== 1024 || h !== 1024) throw new Error(`${file}: ${w}x${h} — the rules require 1024x1024`);

// 4. One whole image: every chunk present with its CRC, ending at IEND with
//    nothing after it.
const blob = head(bytes);
let cursor = 8, sawEnd = false;
while (cursor + 8 <= bytes) {
  const len = blob.readUInt32BE(cursor);
  const kind = blob.toString('latin1', cursor + 4, cursor + 8);
  cursor += 12 + len; // header (length+type) + data + CRC
  if (cursor > bytes) throw new Error(`${file}: chunk ${kind} runs past the file end`);
  if (kind === 'IEND') {
    if (cursor !== bytes) throw new Error(`${file}: data follows IEND`);
    sawEnd = true;
    break;
  }
}
if (!sawEnd) throw new Error(`${file}: missing IEND — not a complete image`);

// 5. Deliver the checked file.
mkdirSync(target, { recursive: true });
const destination = join(target, 'entry.png');
copyFileSync(file, destination);
console.log(`entry.png verified (${w}x${h}, ${bytes} bytes) and written to ${destination}`);
