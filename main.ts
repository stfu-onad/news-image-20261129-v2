// "The World Today" — one-page newspaper for Sunday 29 November 2026.
// Node 22, standard library only. The entry image is entry.png beside this
// file (drawn in this session by draw.py from a generated hero photo); the
// program copies it to /output/entry.png, deterministically, twice.
//
// Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync } from 'node:fs';
import { closeSync, fstatSync, openSync, readSync } from 'node:fs';
import { join } from 'node:path';

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const SRC = new URL('./entry.png', import.meta.url);
const DEST = join(OUT_DIR, 'entry.png');

copyFileSync(SRC, DEST);

// Read-back check: the grader runs the program twice and demands the same
// bytes both times, so a copy that silently differs is a failure worth
// catching here instead of on the server.
const srcBytes = readFileSync(SRC);
const outBytes = readFileSync(DEST);
if (!srcBytes.equals(outBytes)) {
  console.error('main.ts: copied entry.png differs from the source; refusing to pass silently');
  process.exit(1);
}

// Local mirror of the gate's picture limits: report on stderr when the
// image would be refused, but copy it either way — the gate decides.
for (const line of pictureRefusals(SRC, { maxBytes: 1048576, maxWidth: 1024, maxHeight: 1024 })) {
  console.error(line);
}

/** One line per gate limit the picture at `file` breaks, else none. */
function pictureRefusals(
  file: URL,
  limits: { maxBytes: number; maxWidth: number; maxHeight: number },
): string[] {
  const fd = openSync(file, 'r');
  let bytes: number;
  let head: Buffer;
  try {
    bytes = fstatSync(fd).size;
    head = Buffer.alloc(Math.min(bytes, 4 * 1024 * 1024));
    head = head.subarray(0, readSync(fd, head, 0, head.length, 0));
  } finally {
    closeSync(fd);
  }
  const name = file.pathname.slice(file.pathname.lastIndexOf('/') + 1);
  const size = pictureSize(head);
  const found: string[] = [];
  if (bytes > limits.maxBytes) {
    found.push(`picture cap: ${name} is ${bytes.toLocaleString('en-US')} bytes (max ${limits.maxBytes.toLocaleString('en-US')})`);
  }
  if (size === null) {
    found.push(`picture: ${name} is neither a PNG nor a JPEG whose size can be read`);
  } else if (size.width > limits.maxWidth || size.height > limits.maxHeight) {
    found.push(`picture cap: ${name} is ${size.width}x${size.height} pixels (max ${limits.maxWidth}x${limits.maxHeight})`);
  }
  if (found.length === 0) return [];
  const facts = size === null
    ? `${bytes.toLocaleString('en-US')} bytes`
    : `${bytes.toLocaleString('en-US')} bytes, ${size.width}x${size.height} pixels`;
  return [
    `main.ts: copied ${name} (${facts}), but the gate refuses it:`,
    ...found.map((line) => `  ${line}`),
  ];
}

/** Width and height from a PNG IHDR or a JPEG frame header, else null. */
function pictureSize(b: Uint8Array): { width: number; height: number } | null {
  const u16 = (at: number): number => (b[at]! << 8) | b[at + 1]!;
  const u32 = (at: number): number => ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length >= 24 && pngSig.every((v, i) => b[i] === v)
      && String.fromCharCode(...b.subarray(12, 16)) === 'IHDR') {
    return { width: u32(16), height: u32(20) };
  }
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const m = b[at + 1]!;
    if (m === 0xff) at += 1;
    else if (m === 0x01 || (m >= 0xd0 && m <= 0xd8)) at += 2;
    else if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) {
      return { width: u16(at + 7), height: u16(at + 5) };
    } else if (m === 0xd9 || m === 0xda) return null;
    else at += 2 + u16(at + 2);
  }
  return null;
}
